from datetime import datetime
import json
import os
import sqlite3
import paho.mqtt.client as mqtt

BROKER = os.getenv("MQTT_BROKER", "broker.hivemq.com")
PORT = int(os.getenv("MQTT_PORT", "1883"))
DB_PATH = "smart_home_mqtt.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sensor_telemetry (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                intensity REAL,
                temperature REAL,
                recorded_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def extract_value(payload_text: str, key: str):
    try:
        data = json.loads(payload_text)
        if isinstance(data, dict) and key in data:
            return float(data[key])
    except (json.JSONDecodeError, ValueError, TypeError):
        pass
    try:
        return float(payload_text.strip())
    except ValueError:
        return None


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected to broker (rc={reason_code}). Subscribing to sensor/ldr and sensor/lm35...")
    client.subscribe([("sensor/ldr", 1), ("sensor/lm35", 1)])


def on_message(client, userdata, msg):
    payload_text = msg.payload.decode("utf-8", errors="replace")
    intensity = extract_value(payload_text, "intensity") if msg.topic == "sensor/ldr" else None
    temperature = extract_value(payload_text, "temperature") if msg.topic == "sensor/lm35" else None
    recorded_at = datetime.utcnow().isoformat()

    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO sensor_telemetry (topic, intensity, temperature, recorded_at)
            VALUES (?, ?, ?, ?)
            """,
            (msg.topic, intensity, temperature, recorded_at),
        )
        conn.commit()

    print(f"Saved [{msg.topic}] intensity={intensity} temperature={temperature} at {recorded_at}")


def main():
    init_db()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_forever()


if __name__ == "__main__":
    main()
