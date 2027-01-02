import urllib.request
import urllib.error
import json


def req(method, url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


if __name__ == "__main__":
    print("Testing Task 1 (port 5001)...")
    print(req("POST", "http://127.0.0.1:5001/readings", {"temperature": 22.5, "humidity": 60}))
    print(req("GET", "http://127.0.0.1:5001/readings/below-threshold?field=temperature&threshold=25"))

    print("Testing Task 2 (port 5002)...")
    print(req("POST", "http://127.0.0.1:5002/moisture", {"sensor_id": "S1", "moisture_level": 28.0}))
    print(req("GET", "http://127.0.0.1:5002/moisture/below-threshold?threshold=35"))

    print("Testing Task 3 (port 5003)...")
    print(req("POST", "http://127.0.0.1:5003/update", {"light_status": "ON", "fan_status": "OFF", "temperature": 27.4}))
    print(req("GET", "http://127.0.0.1:5003/status"))
