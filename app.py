from flask import Flask, render_template, jsonify, request 
import random
from datetime import datetime, timedelta
import numpy as np
app = Flask(__name__)

# ─── MOCK DATA ───────────────────────────────────────────────────────────────

STATIONS = [
    {"id": 1, "name": "Gangotri",       "lat": 30.99, "lng": 79.07, "state": "Uttarakhand", "status": "good"},
    {"id": 2, "name": "Haridwar",        "lat": 29.95, "lng": 78.16, "state": "Uttarakhand", "status": "good"},
    {"id": 3, "name": "Kanpur",          "lat": 26.46, "lng": 80.33, "state": "Uttar Pradesh", "status": "good"},
    {"id": 4, "name": "Allahabad",       "lat": 25.44, "lng": 81.84, "state": "Uttar Pradesh", "status": "moderate"},
    {"id": 5, "name": "Varanasi Central","lat": 25.32, "lng": 83.01, "state": "Uttar Pradesh", "status": "moderate"},
    {"id": 6, "name": "Patna Riverbank", "lat": 25.59, "lng": 85.13, "state": "Bihar",         "status": "verypoor"},
    {"id": 7, "name": "Bhagalpur",       "lat": 25.25, "lng": 86.98, "state": "Bihar",         "status": "poor"},
    {"id": 8, "name": "Kolkata Ghats",   "lat": 22.56, "lng": 88.36, "state": "West Bengal",   "status": "poor"},
]

STATION_READINGS = {
    1: {"BOD": 1.2, "COD": 2.1, "DO": 8.9, "pH": 7.2, "Coliform": 45,   "Turbidity": 5},
    2: {"BOD": 3.1, "COD": 6.6, "DO": 7.4, "pH": 7.5, "Coliform": 120,  "Turbidity": 12},
    3: {"BOD": 4.8, "COD": 9.2, "DO": 6.1, "pH": 7.8, "Coliform": 380,  "Turbidity": 28},
    4: {"BOD": 5.4, "COD": 11.0,"DO": 5.5, "pH": 7.9, "Coliform": 620,  "Turbidity": 40},
    5: {"BOD": 6.8, "COD": 14.2,"DO": 4.9, "pH": 8.1, "Coliform": 940,  "Turbidity": 55},
    6: {"BOD":19.9, "COD": 38.0,"DO": 2.8, "pH": 8.6, "Coliform": 4200, "Turbidity": 120},
    7: {"BOD":12.1, "COD": 24.0,"DO": 3.5, "pH": 8.3, "Coliform": 2100, "Turbidity": 85},
    8: {"BOD": 9.4, "COD": 18.5,"DO": 4.2, "pH": 8.0, "Coliform": 1800, "Turbidity": 70},
}

ALERTS = [
    {"id": 1, "station": "Patna Riverbank", "type": "Coliform Spike",        "severity": "critical", "time": "1 hr ago",  "value": "4200 MPN/100ml"},
    {"id": 2, "station": "Varanasi Central","type": "BOD Rise",              "severity": "warning",  "time": "3 hrs ago", "value": "6.8 mg/L"},
    {"id": 3, "station": "Patna Riverbank", "type": "Low Dissolved Oxygen",  "severity": "critical", "time": "4 hrs ago", "value": "2.8 mg/L"},
    {"id": 4, "station": "Allahabad",       "type": "Industrial Discharge",  "severity": "warning",  "time": "6 hrs ago", "value": "pH 8.9"},
    {"id": 5, "station": "Bhagalpur",       "type": "Turbidity Spike",       "severity": "warning",  "time": "8 hrs ago", "value": "85 NTU"},
    {"id": 6, "station": "Kolkata Ghats",   "type": "Sewage Overflow",       "severity": "warning",  "time": "12 hrs ago","value": "COD 18.5"},
]

CHALLENGES = [
    {
        "id": 1,
        "tag": "Daily",
        "pts": 50,
        "title": "Low-Cost Coliform Filter",
        "desc": "Design a filter for removing coliform bacteria near Patna ghats using locally available materials (cost < ₹500).",
        "submissions": 12,
        "deadline": "2 hrs left",
        "color": "blue",
    },
    {
        "id": 2,
        "tag": "Weekly",
        "pts": 120,
        "title": "Floating Biomass Harvester",
        "desc": "Propose a floating device that removes industrial waste near Kanpur without disrupting fish migration routes.",
        "submissions": 5,
        "deadline": "4 days left",
        "color": "orange",
    },
    {
        "id": 3,
        "tag": "Research",
        "pts": 200,
        "title": "AI vs Human Creativity",
        "desc": "Submit an original culturally-rooted community solution for ghat cleanliness that an AI could NOT generate on its own.",
        "submissions": 3,
        "deadline": "7 days left",
        "color": "green",
    },
    {
        "id": 4,
        "tag": "Bonus",
        "pts": 75,
        "title": "Sediment Trap Design",
        "desc": "Create a passive sediment trap design for tributaries that doesn't require maintenance more than once per season.",
        "submissions": 8,
        "deadline": "3 days left",
        "color": "purple",
    },
]

LEADERBOARD = [
    {"rank": 1, "name": "Mannesh R.",  "pts": 340, "solved": 7,  "streak": 5},
    {"rank": 2, "name": "Haady A.",    "pts": 290, "solved": 6,  "streak": 3},
    {"rank": 3, "name": "Aymaan K.",   "pts": 275, "solved": 5,  "streak": 4},
    {"rank": 4, "name": "Kanek P.",    "pts": 240, "solved": 5,  "streak": 2},
    {"rank": 5, "name": "Miqdad S.",   "pts": 210, "solved": 4,  "streak": 1},
    {"rank": 6, "name": "Riya M.",     "pts": 180, "solved": 4,  "streak": 3},
    {"rank": 7, "name": "Arjun T.",    "pts": 165, "solved": 3,  "streak": 0},
    {"rank": 8, "name": "Priya S.",    "pts": 140, "solved": 3,  "streak": 2},
    {"rank": 9, "name": "Rohit D.",    "pts": 110, "solved": 2,  "streak": 1},
    {"rank":10, "name": "Fatima Z.",   "pts":  90, "solved": 2,  "streak": 0},
]

# ─── ROUTES ──────────────────────────────────────────────────────────────────

@app.route("/")
def dashboard():
    return render_template("dashboard.html",
        stations=STATIONS,
        alerts=ALERTS[:4],
        active="dashboard"
    )

@app.route("/map")
def map_view():
    return render_template("map.html",
        stations=STATIONS,
        active="map"
    )

@app.route("/reports")
def reports():
    return render_template("reports.html",
        stations=STATIONS,
        active="reports"
    )

@app.route("/data-explorer")
def data_explorer():
    return render_template("data_explorer.html",
        stations=STATIONS,
        active="data_explorer"
    )

@app.route("/challenges")
def challenges():
    return render_template("challenges.html",
        challenges=CHALLENGES,
        leaderboard=LEADERBOARD,
        active="challenges"
    )

# ─── API ENDPOINTS ───────────────────────────────────────────────────────────

@app.route("/api/station/<int:station_id>")
def api_station(station_id):
    station = next((s for s in STATIONS if s["id"] == station_id), None)
    if not station:
        return jsonify({"error": "Not found"}), 404
    readings = STATION_READINGS.get(station_id, {})
    # Add slight random variation to simulate live data
    live = {k: round(v * random.uniform(0.92, 1.08), 2) for k, v in readings.items()}
    return jsonify({"station": station, "readings": live})

@app.route("/api/trend/<int:station_id>")
def api_trend(station_id):
    base = STATION_READINGS.get(station_id, {"BOD": 5, "COD": 10, "Coliform": 500})
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    def gen(val, noise=0.25):
        return [round(val * random.uniform(1 - noise, 1 + noise), 1) for _ in days]
    return jsonify({
        "labels": days,
        "BOD":      gen(base["BOD"]),
        "COD":      gen(base["COD"]),
        "Coliform": gen(base["Coliform"], 0.4),
        "DO":       gen(base.get("DO", 5)),
    })

@app.route("/api/all-readings")
def api_all_readings():
    result = []
    for s in STATIONS:
        r = STATION_READINGS.get(s["id"], {})
        live = {k: round(v * random.uniform(0.95, 1.05), 2) for k, v in r.items()}
        result.append({"station": s["name"], "state": s["state"], "status": s["status"], **live})
    return jsonify(result)

@app.route("/api/submit-challenge", methods=["POST"])
def submit_challenge():
    data = request.json
    # In a real app this would save to DB
    return jsonify({"success": True, "message": f"Idea submitted for Challenge #{data.get('challenge_id')}! +{data.get('pts')} pts added."})

@app.route("/api/alerts")
def api_alerts():
    return jsonify(ALERTS)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
