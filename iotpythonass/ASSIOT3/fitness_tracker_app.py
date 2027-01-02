from datetime import datetime
import json
import os
import sqlite3
from flask import Flask, jsonify, request
import paho.mqtt.client as mqtt

app = Flask(__name__)
DB_PATH = "fitness_tracker.db"

MQTT_BROKER = os.getenv("MQTT_BROKER", "broker.hivemq.com")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
STATUS_TOPIC = "health/status"

mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_connected = False


def init_mqtt():
    global mqtt_connected
    try:
        mqtt_client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
        mqtt_client.loop_start()
        mqtt_connected = True
    except Exception as exc:
        mqtt_connected = False
        print(f"MQTT warning: could not connect to {MQTT_BROKER}:{MQTT_PORT} ({exc})")


def publish_health_status(method_name: str, status: str, detail: str = ""):
    payload = json.dumps(
        {
            "method": method_name,
            "status": status,
            "detail": detail,
            "timestamp": datetime.utcnow().isoformat(),
        }
    )
    if not mqtt_connected:
        init_mqtt()
    try:
        mqtt_client.publish(STATUS_TOPIC, payload, qos=1)
    except Exception as exc:
        print(f"MQTT publish failed for {method_name}: {exc}")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS fitness_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                age INTEGER NOT NULL,
                city TEXT NOT NULL,
                steps INTEGER NOT NULL DEFAULT 0,
                pulse INTEGER NOT NULL DEFAULT 72,
                spo2 REAL NOT NULL DEFAULT 98.0,
                body_temp_f REAL NOT NULL DEFAULT 98.6,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def evaluate_health(row: dict) -> dict:
    return {
        "steps_healthy": 8000 <= row["steps"] <= 12000,
        "pulse_healthy": 60 <= row["pulse"] <= 100,
        "spo2_healthy": 95.0 <= row["spo2"] <= 99.0,
        "body_temp_healthy": 97.6 <= row["body_temp_f"] <= 99.6,
    }


@app.route("/add", methods=["POST"])
def add_user_health():
    data = request.get_json(silent=True) or {}
    required = ["name", "age", "city", "steps", "pulse", "spo2", "body_temp_f"]
    missing = [k for k in required if k not in data]
    if missing:
        publish_health_status("/add", "failure", f"Missing fields: {', '.join(missing)}")
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    now = datetime.utcnow().isoformat()
    try:
        with get_db() as conn:
            conn.execute(
                """
                INSERT INTO fitness_users
                    (name, age, city, steps, pulse, spo2, body_temp_f, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(data["name"]).strip(),
                    int(data["age"]),
                    str(data["city"]).strip(),
                    int(data["steps"]),
                    int(data["pulse"]),
                    float(data["spo2"]),
                    float(data["body_temp_f"]),
                    now,
                ),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM fitness_users WHERE name = ?",
                (str(data["name"]).strip(),),
            ).fetchone()
    except sqlite3.IntegrityError:
        publish_health_status("/add", "failure", "User already exists")
        return jsonify({"error": "User with this name already exists"}), 409
    except (ValueError, TypeError) as exc:
        publish_health_status("/add", "failure", str(exc))
        return jsonify({"error": f"Invalid field value: {exc}"}), 400

    record = dict(row)
    record["health_checks"] = evaluate_health(record)
    publish_health_status("/add", "success", f"Added user {record['name']}")
    return jsonify(record), 201


@app.route("/all", methods=["GET"])
def all_users():
    try:
        with get_db() as conn:
            rows = conn.execute("SELECT * FROM fitness_users ORDER BY id ASC").fetchall()
        records = []
        for r in rows:
            item = dict(r)
            item["health_checks"] = evaluate_health(item)
            records.append(item)
        publish_health_status("/all", "success", f"Returned {len(records)} users")
        return jsonify(records)
    except Exception as exc:
        publish_health_status("/all", "failure", str(exc))
        return jsonify({"error": str(exc)}), 500


@app.route("/info", methods=["GET"])
def user_info():
    name = request.args.get("name", "").strip()
    if not name:
        publish_health_status("/info", "failure", "Missing query param 'name'")
        return jsonify({"error": "Query parameter 'name' is required"}), 400

    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM fitness_users WHERE LOWER(name) = LOWER(?)", (name,)
        ).fetchone()

    if not row:
        publish_health_status("/info", "failure", f"User '{name}' not found")
        return jsonify({"error": "User not found"}), 404

    record = dict(row)
    record["health_checks"] = evaluate_health(record)
    publish_health_status("/info", "success", f"Fetched info for {record['name']}")
    return jsonify(record)


@app.route("/update", methods=["PUT", "PATCH", "POST"])
def update_city():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    city = str(data.get("city", "")).strip()
    if not name or not city:
        publish_health_status("/update", "failure", "name and city are required")
        return jsonify({"error": "name and city are required"}), 400

    now = datetime.utcnow().isoformat()
    with get_db() as conn:
        cur = conn.execute(
            "UPDATE fitness_users SET city = ?, updated_at = ? WHERE LOWER(name) = LOWER(?)",
            (city, now, name),
        )
        conn.commit()
        if cur.rowcount == 0:
            publish_health_status("/update", "failure", f"User '{name}' not found")
            return jsonify({"error": "User not found"}), 404
        row = conn.execute(
            "SELECT * FROM fitness_users WHERE LOWER(name) = LOWER(?)", (name,)
        ).fetchone()

    record = dict(row)
    record["health_checks"] = evaluate_health(record)
    publish_health_status("/update", "success", f"Updated {record['name']} city to {city}")
    return jsonify(record)


@app.route("/steps", methods=["GET"])
def max_steps_user():
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM fitness_users ORDER BY steps DESC, id ASC LIMIT 1"
        ).fetchone()
    if not row:
        publish_health_status("/steps", "failure", "No users in database")
        return jsonify({"error": "No users found"}), 404

    record = dict(row)
    record["health_checks"] = evaluate_health(record)
    publish_health_status("/steps", "success", f"Max steps user: {record['name']}")
    return jsonify(record)


if __name__ == "__main__":
    init_db()
    init_mqtt()
    app.run(host="0.0.0.0", port=5000, debug=True)
