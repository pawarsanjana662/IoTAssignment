from datetime import datetime
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "smart_home.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS smart_home_state (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                light_status TEXT NOT NULL,
                fan_status TEXT NOT NULL,
                temperature REAL NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def normalize_status(value: str) -> str:
    val = str(value).strip().upper()
    if val in ("ON", "1", "TRUE"):
        return "ON"
    if val in ("OFF", "0", "FALSE"):
        return "OFF"
    raise ValueError("Status must be ON or OFF")


@app.route("/update", methods=["POST"])
def update_state():
    data = request.get_json(silent=True) or {}
    missing = [k for k in ("light_status", "fan_status", "temperature") if k not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    try:
        light_status = normalize_status(data["light_status"])
        fan_status = normalize_status(data["fan_status"])
        temperature = float(data["temperature"])
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    updated_at = datetime.utcnow().isoformat()
    with get_db() as conn:
        cur = conn.execute(
            """
            INSERT INTO smart_home_state (light_status, fan_status, temperature, updated_at)
            VALUES (?, ?, ?, ?)
            """,
            (light_status, fan_status, temperature, updated_at),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM smart_home_state WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    return jsonify(dict(row)), 201


@app.route("/status", methods=["GET"])
def get_status():
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM smart_home_state ORDER BY id DESC LIMIT 1"
        ).fetchone()
    if not row:
        return jsonify({"error": "No sensor data recorded yet"}), 404
    return jsonify(
        {
            "light_status": row["light_status"],
            "fan_status": row["fan_status"],
            "temperature": row["temperature"],
            "updated_at": row["updated_at"],
        }
    )


@app.route("/history", methods=["GET"])
def get_history():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM smart_home_state ORDER BY id DESC LIMIT 50"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5003, debug=True)
