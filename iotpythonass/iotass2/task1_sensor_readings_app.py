from datetime import datetime
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "sensor_readings.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sensor_readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                temperature REAL NOT NULL,
                humidity REAL NOT NULL,
                timestamp TEXT NOT NULL
            )
            """
        )
        conn.commit()


@app.route("/readings", methods=["POST"])
def create_reading():
    data = request.get_json(silent=True) or {}
    if "temperature" not in data or "humidity" not in data:
        return jsonify({"error": "temperature and humidity are required"}), 400

    timestamp = data.get("timestamp") or datetime.utcnow().isoformat()
    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO sensor_readings (temperature, humidity, timestamp) VALUES (?, ?, ?)",
            (float(data["temperature"]), float(data["humidity"]), timestamp),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM sensor_readings WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    return jsonify(dict(row)), 201


@app.route("/readings", methods=["GET"])
def list_readings():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM sensor_readings ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/readings/<int:reading_id>", methods=["GET"])
def get_reading(reading_id: int):
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM sensor_readings WHERE id = ?", (reading_id,)
        ).fetchone()
    if not row:
        return jsonify({"error": "Reading not found"}), 404
    return jsonify(dict(row))


@app.route("/readings/<int:reading_id>", methods=["PUT", "PATCH"])
def update_reading(reading_id: int):
    data = request.get_json(silent=True) or {}
    with get_db() as conn:
        existing = conn.execute(
            "SELECT * FROM sensor_readings WHERE id = ?", (reading_id,)
        ).fetchone()
        if not existing:
            return jsonify({"error": "Reading not found"}), 404

        temperature = float(data.get("temperature", existing["temperature"]))
        humidity = float(data.get("humidity", existing["humidity"]))
        timestamp = data.get("timestamp", existing["timestamp"])

        conn.execute(
            """
            UPDATE sensor_readings
            SET temperature = ?, humidity = ?, timestamp = ?
            WHERE id = ?
            """,
            (temperature, humidity, timestamp, reading_id),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM sensor_readings WHERE id = ?", (reading_id,)
        ).fetchone()
    return jsonify(dict(row))


@app.route("/readings/<int:reading_id>", methods=["DELETE"])
def delete_reading(reading_id: int):
    with get_db() as conn:
        cur = conn.execute(
            "DELETE FROM sensor_readings WHERE id = ?", (reading_id,)
        )
        conn.commit()
    if cur.rowcount == 0:
        return jsonify({"error": "Reading not found"}), 404
    return jsonify({"deleted": reading_id})


@app.route("/readings/below-threshold", methods=["GET"])
def readings_below_threshold():
    field = request.args.get("field", "temperature")
    threshold_raw = request.args.get("threshold")
    if field not in ("temperature", "humidity"):
        return jsonify({"error": "field must be 'temperature' or 'humidity'"}), 400
    if threshold_raw is None:
        return jsonify({"error": "threshold query parameter is required"}), 400

    threshold = float(threshold_raw)
    with get_db() as conn:
        rows = conn.execute(
            f"SELECT * FROM sensor_readings WHERE {field} < ? ORDER BY id DESC",
            (threshold,),
        ).fetchall()
    return jsonify({"field": field, "threshold": threshold, "records": [dict(r) for r in rows]})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001, debug=True)
