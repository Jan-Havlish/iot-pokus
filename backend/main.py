import os

import requests
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
IPS_FILE = "devices.txt"


def load_ips():
    """Vrátí pole IP adress z textového souboru na serveru."""
    if not os.path.exists(IPS_FILE):
        return []
    with open(IPS_FILE) as f:
        return [l.strip() for l in f if l.strip()]


def save_ips(ips):
    with open(IPS_FILE, "w") as f:
        f.write("\n".join(ips))


def fetch_schema(ip):
    r = requests.get(f"http://{ip}/", timeout=10)
    r.raise_for_status()

    try:
        return r.json()
    except ValueError:
        return {"error": "Invalid JSON", "status_code": r.status_code, "text": r.text}


def fetch_value(ip, route):
    route = route.strip()

    r = requests.get(f"http://{ip}/get/{route}", timeout=10)
    r.raise_for_status()

    try:
        return r.json()
    except ValueError:
        return {"error": "Invalid JSON", "status_code": r.status_code, "text": r.text}


def fetch_device(ip):
    """Vrátí schéma + aktuální hodnoty GET rout, nebo chybu."""
    try:
        schema = fetch_schema(ip)
        gets = []
        for item in schema.get("get", []):
            try:
                print(item["route"], item, "route")
                value = fetch_value(ip, item["route"])
            except Exception as e:
                value = f"chyba: {e}"
            gets.append({**item, "value": value})
        return {"ip": ip, "ok": True, "gets": gets, "sets": schema.get("set", [])}
    except Exception as e:
        return {"ip": ip, "ok": False, "error": str(e)}


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        ips = [l.strip() for l in request.form.get("ips", "").splitlines() if l.strip()]
        save_ips(ips)
        return redirect(url_for("index"))

    ips = load_ips()
    devices = [fetch_device(ip) for ip in ips]
    return render_template("index.html", ips=ips, devices=devices)


@app.route("/set", methods=["POST"])
def do_set():
    ip = request.form["ip"]
    route = request.form["route"]
    value = request.form["value"]
    if value.startswith("#"):  # color picker → hex string
        print(value)
        value = value.lstrip("#")
        # převod od chatgpt
        r = int(value[0:2], 16)
        g = int(value[2:4], 16)
        b = int(value[4:6], 16)
        value = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
        print(value)
    try:
        requests.get(f"http://{ip}/set/{route}/{value}", timeout=10)
    except Exception:
        pass
    return redirect(url_for("index"))


if __name__ == "__main__":
    print("server started")
    app.run(debug=True, port=5000)
