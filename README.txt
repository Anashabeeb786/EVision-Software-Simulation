EVision – Backend-Powered Software Simulation
==============================================

WHAT THIS IS
------------
A local Python Flask backend + browser frontend for demonstrating the proposed
Edge AI Based Smart EV Charging Station Optimizer.

RUN ON WINDOWS
--------------
1. Install Python 3.10 or newer.
2. Extract this ZIP file.
3. Open the extracted EVision_Software_Simulation folder.
4. Open Command Prompt or PowerShell in that folder.
5. Create a virtual environment (recommended):
      py -m venv .venv
      .venv\Scripts\activate
6. Install requirements:
      pip install -r requirements.txt
7. Start the application:
      py app.py
8. Open Chrome and visit:
      http://127.0.0.1:5000

DEMO LOGIN
----------
Username: admin
Password: EVision@123
Use the Log out button in the dashboard to end the demo session.

FEATURES
--------
- Flask backend API.
- Simulated voltage, current and temperature values (refresh every 3 seconds).
- Rule-based illustrative arrival and charging-duration estimates.
- Software-only 50%, 70%, 100% charging-level control.
- MQTT-style topic/payload demonstration and backend activity log.
- Responsive frontend dashboard and telemetry chart.

IMPORTANT TECHNICAL LIMITATIONS
-------------------------------
This is a software simulation. It does NOT connect to:
- A physical ESP32 board or real sensors.
- A real relay, EV charger, battery, or mains electricity.
- An MQTT broker or ThingsBoard server.
- A trained or validated machine-learning model.

The sensor readings are randomly generated. The prediction endpoint uses a
simple illustrative heuristic, not machine learning. The MQTT demo creates
and displays a sample payload locally; it does not publish it to a broker.
The charging-level endpoint changes software state only and does not control
electrical power.

HOW TO EXPLAIN IT
-----------------
"I developed a Python Flask backend and a browser-based frontend to simulate
the proposed EV charging optimizer. The backend generates sample sensor
telemetry, provides illustrative prediction estimates, handles software-only
charging-level selection, and creates an MQTT-style sample payload. The
architecture represents how ESP32, sensors, MQTT and ThingsBoard could fit
together. Physical hardware and live cloud integration are future extensions."

Do not describe simulated readings as real sensor measurements or the
heuristic estimate as a trained AI model.

LOGIN NOTE
----------
The included login is basic demo authentication using a local Flask session and hard-coded demo credentials. It is suitable only for a local academic demonstration, not public deployment.
