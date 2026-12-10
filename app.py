from flask import Flask, jsonify, render_template, request, redirect, url_for, session, flash
from datetime import datetime
from collections import deque
import random
import threading
import time

app = Flask(__name__)
app.secret_key = "evvision-demo-session-key-change-before-deployment"
DEMO_USERNAME = "admin"
DEMO_PASSWORD = "EVision@123"

state = {
    "voltage": 230.0,
    "current": 12.0,
    "temperature": 35.0,
    "charging_level": 70,
    "charging_status": "Active",
    "relay_status": "SIMULATED ON",
    "arrival_probability": 85,
    "duration_minutes": 45,
    "events": deque(maxlen=20),
    "history": deque(maxlen=30),
}
lock = threading.Lock()

def log_event(message, kind="INFO"):
    state["events"].appendleft({
        "time": datetime.now().strftime("%H:%M:%S"),
        "kind": kind,
        "message": message
    })

def update_simulated_sensors():
    """Generate illustrative readings; these are not from physical sensors."""
    with lock:
        state["voltage"] = round(random.uniform(226, 234), 1)
        state["current"] = round(random.uniform(7.0, 16.0) * state["charging_level"] / 70, 1)
        state["temperature"] = round(random.uniform(31, 39), 1)
        state["history"].append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "voltage": state["voltage"],
            "current": state["current"],
            "temperature": state["temperature"]
        })

def generate_prediction():
    """Transparent rule-based demo estimate, not a trained ML model."""
    with lock:
        # Illustrative heuristic: higher temperature slightly reduces displayed arrival score.
        arrival = max(55, min(96, int(88 - max(0, state["temperature"] - 35) * 2 + random.randint(-5, 5))))
        duration = max(25, min(100, int(60 - (state["charging_level"] - 50) * 0.45 + random.randint(-8, 8))))
        state["arrival_probability"] = arrival
        state["duration_minutes"] = duration
        log_event(f"Generated demo prediction: arrival {arrival}%, duration {duration} min", "AI")
        return arrival, duration

def background_simulator():
    while True:
        update_simulated_sensors()
        time.sleep(3)

log_event("Software simulation started. No physical ESP32 or sensors connected.")
threading.Thread(target=background_simulator, daemon=True).start()

@app.route("/")
def index():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("index.html", username=session.get("username", "admin"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == DEMO_USERNAME and password == DEMO_PASSWORD:
            session.clear()
            session["logged_in"] = True
            session["username"] = username
            log_event("Demo user logged in to the EVision dashboard.", "AUTH")
            return redirect(url_for("index"))
        return render_template("login.html", error="Incorrect username or password.")
    if session.get("logged_in"):
        return redirect(url_for("index"))
    return render_template("login.html")

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/api/status")
def api_status():
    if not session.get("logged_in"):
        return jsonify({"error": "Please log in."}), 401
    with lock:
        return jsonify({
            "voltage": state["voltage"],
            "current": state["current"],
            "temperature": state["temperature"],
            "charging_level": state["charging_level"],
            "charging_status": state["charging_status"],
            "relay_status": state["relay_status"],
            "arrival_probability": state["arrival_probability"],
            "duration_minutes": state["duration_minutes"],
            "history": list(state["history"]),
            "events": list(state["events"]),
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "mode": "SOFTWARE SIMULATION"
        })

@app.route("/api/predict", methods=["POST"])
def api_predict():
    if not session.get("logged_in"):
        return jsonify({"error": "Please log in."}), 401
    arrival, duration = generate_prediction()
    return jsonify({"arrival_probability": arrival, "duration_minutes": duration,
                    "note": "Rule-based illustrative estimate; not a trained ML model."})

@app.route("/api/charging-level", methods=["POST"])
def api_charging_level():
    if not session.get("logged_in"):
        return jsonify({"error": "Please log in."}), 401
    data = request.get_json(silent=True) or {}
    level = data.get("level")
    if level not in (50, 70, 100):
        return jsonify({"error": "Choose 50, 70, or 100."}), 400
    with lock:
        state["charging_level"] = level
        state["relay_status"] = "SIMULATED ON" if level > 0 else "SIMULATED OFF"
        log_event(f"Demo charging level changed to {level}%. No physical relay is operated.", "CONTROL")
    return jsonify({"charging_level": level, "relay_status": state["relay_status"],
                    "note": "UI/software simulation only; no electrical power is controlled."})

@app.route("/api/mqtt-demo", methods=["POST"])
def api_mqtt_demo():
    if not session.get("logged_in"):
        return jsonify({"error": "Please log in."}), 401
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "evstation/demo/telemetry")
    with lock:
        payload = {
            "voltage": state["voltage"],
            "current": state["current"],
            "temperature": state["temperature"],
            "charging_level": state["charging_level"]
        }
        log_event(f"MQTT-style demo message prepared on topic '{topic}' (not sent to a broker).", "MQTT")
    return jsonify({"topic": topic, "payload": payload,
                    "status": "SIMULATED MESSAGE CREATED",
                    "note": "No MQTT broker connection is configured."})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
