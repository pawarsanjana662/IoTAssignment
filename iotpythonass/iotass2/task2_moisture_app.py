from datetime import datetime
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "moisture_readings.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS moisture_readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sensor_id TEXT NOT NULL,
                moisture_level REAL NOT NULL,
                recorded_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


@app.route("/moisture", methods=["POST"])
def create_moisture():
    data = request.get_json(silent=True) or {}
    sensor_id = data.get("sensor_id") or data.get("Sensor ID")
    moisture_level = data.get("moisture_level")
    if moisture_level is None:
        moisture_level = data.get("Moisture level")

    if not sensor_id or moisture_level is None:
        return jsonify({"error": "sensor_id and moisture_level are required"}), 400

    recorded_at = (
        data.get("recorded_at")
        or data.get("Date and Time")
        or datetime.utcnow().isoformat()
    )
    with get_db() as conn:
        cur = conn.execute(
            """
            INSERT INTO moisture_readings (sensor_id, moisture_level, recorded_at)
            VALUES (?, ?, ?)
            """,
            (str(sensor_id), float(moisture_level), str(recorded_at)),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM moisture_readings WHERE id = ?", (cur.lastrowid,)
        ).fetchone()
    return jsonify(dict(row)), 201


@app.route("/moisture", methods=["GET"])
def list_moisture():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM moisture_readings ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/moisture/<int:record_id>", methods=["GET"])
def get_moisture(record_id: int):
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM moisture_readings WHERE id = ?", (record_id,)
        ).fetchone()
    if not row:
        return jsonify({"error": "Record not found"}), 404
    return jsonify(dict(row))


@app.route("/moisture/<int:record_id>", methods=["PUT", "PATCH"])
def update_moisture(record_id: int):
    data = request.get_json(silent=True) or {}
    with get_db() as conn:
        existing = conn.execute(
            "SELECT * FROM moisture_readings WHERE id = ?", (record_id,)
        ).fetchone()
        if not existing:
            return jsonify({"error": "Record not found"}), 404

        sensor_id = data.get("sensor_id", data.get("Sensor ID", existing["sensor_id"]))
        moisture_level = data.get(
            "moisture_level", data.get("Moisture level", existing["moisture_level"])
        )
        recorded_at = data.get(
            "recorded_at", data.get("Date and Time", existing["recorded_at"])
        )

        conn.execute(
            """
            UPDATE moisture_readings
            SET sensor_id = ?, moisture_level = ?, recorded_at = ?
            WHERE id = ?
            """,
            (str(sensor_id), float(moisture_level), str(recorded_at), record_id),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM moisture_readings WHERE id = ?", (record_id,)
        ).fetchone()
    return jsonify(dict(row))


@app.route("/moisture/<int:record_id>", methods=["DELETE"])
def delete_moisture(record_id: int):
    with get_db() as conn:
        cur = conn.execute(
            "DELETE FROM moisture_readings WHERE id = ?", (record_id,)
        )
        conn.commit()
    if cur.rowcount == 0:
        return jsonify({"error": "Record not found"}), 404
    return jsonify({"deleted": record_id})


@app.route("/moisture/below-threshold", methods=["GET"])
def moisture_below_threshold():
    threshold_raw = request.args.get("threshold")
    if threshold_raw is None:
        return jsonify({"error": "threshold query parameter is required"}), 400

    threshold = float(threshold_raw)
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM moisture_readings WHERE moisture_level < ? ORDER BY id DESC",
            (threshold,),
        ).fetchall()
    return jsonify({"threshold": threshold, "records": [dict(r) for r in rows]})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5002, debug=True)
