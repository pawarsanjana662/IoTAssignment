import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:5000"


def call(method, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(f"{BASE}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


if __name__ == "__main__":
    print("1. /add ->", call("POST", "/add", {
        "name": "Aarav",
        "age": 24,
        "city": "Pune",
        "steps": 11200,
        "pulse": 74,
        "spo2": 98.2,
        "body_temp_f": 98.4,
    }))
    print("2. /all ->", call("GET", "/all"))
    print("3. /info ->", call("GET", "/info?name=Aarav"))
    print("4. /update ->", call("PUT", "/update", {"name": "Aarav", "city": "Mumbai"}))
    print("5. /steps ->", call("GET", "/steps"))
