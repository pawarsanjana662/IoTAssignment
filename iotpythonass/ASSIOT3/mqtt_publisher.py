import json
import os
import random
import time
import paho.mqtt.client as mqtt

BROKER = os.getenv("MQTT_BROKER", "broker.hivemq.com")
PORT = int(os.getenv("MQTT_PORT", "1883"))
TOPIC_LDR = "sensor/ldr"
TOPIC_LM35 = "sensor/lm35"


def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    print(f"Publishing to {BROKER}:{PORT} on {TOPIC_LDR} and {TOPIC_LM35} (Ctrl+C to stop)")
    try:
        while True:
            intensity = round(random.uniform(120.0, 950.0), 2)
            temperature = round(random.uniform(21.0, 34.5), 2)

            client.publish(TOPIC_LDR, json.dumps({"intensity": intensity}), qos=1)
            client.publish(TOPIC_LM35, json.dumps({"temperature": temperature}), qos=1)
            print(f"Published -> ldr={intensity}, lm35={temperature}")
            time.sleep(3)
    except KeyboardInterrupt:
        print("Stopped publisher.")
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
