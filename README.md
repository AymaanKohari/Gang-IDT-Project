# Ganga Pollution Tracker 💧
**IDT Spring 2026 — L3G1 Group 9**
Team: Mannesh, Haady, Aymaan, Kanek, Miqdad

---

## Quick Setup (VS Code)

### Step 1 — Install Python
Make sure Python 3.10+ is installed.
Check: open a terminal and run `python --version`
Download from: https://www.python.org/downloads/

---

### Step 2 — Open the project in VS Code
1. Unzip / copy the `ganga_tracker` folder somewhere (e.g. Desktop)
2. Open VS Code → File → Open Folder → select `ganga_tracker`

---

### Step 3 — Create a virtual environment
Open the VS Code terminal (Ctrl + ` ) and run:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear in your terminal prompt.

---

### Step 4 — Install dependencies
```bash
pip install -r requirements.txt
```

---

### Step 5 — Run the app
```bash
python app.py
```

You'll see:
```
 * Running on http://127.0.0.1:5000
```

Open your browser and go to: **http://localhost:5000**

---

## Enabling Real-Time Data (Optional)

The app works out of the box with realistic mock data.
To pull actual Ganga water quality readings:

1. Register for a **free** API key at https://data.gov.in/user/register
2. Copy `.env.example` → rename it `.env`
3. Paste your key: `DATAGOV_API_KEY=your_key_here`
4. Install dotenv: `pip install python-dotenv`
5. Add these two lines at the top of `app.py`:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```
6. Restart the app — it will automatically use real data when available,
   and fall back to mock data if the API is down.

---

## Project Structure

```
ganga_tracker/
├── app.py                  ← Flask server + all routes + mock data
├── real_data.py            ← Real-time data fetcher (data.gov.in)
├── requirements.txt        ← Python dependencies
├── .env.example            ← Rename to .env and add your API key
│
├── templates/
│   ├── base.html           ← Nav bar, footer, shared layout
│   ├── dashboard.html      ← Main dashboard (map + charts + alerts)
│   ├── map.html            ← Full-screen interactive map
│   ├── reports.html        ← Report generator + data table
│   ├── data_explorer.html  ← Multi-chart data comparison
│   └── challenges.html     ← Student challenges + leaderboard
│
└── static/
    ├── css/style.css       ← All styling
    └── js/main.js          ← Shared JS (search, toast, refresh)
```

---

## Pages / Tabs

| Tab | URL | What it shows |
|-----|-----|---------------|
| Dashboard | `/` | Live metrics, Leaflet map, trend chart, alerts |
| Map View | `/map` | Full-screen map, filter by status/state, click for readings |
| Reports | `/reports` | Generate line/bar/radar charts, export CSV |
| Data Explorer | `/data-explorer` | BOD/COD/DO comparisons, scatter plots, radar |
| Challenges | `/challenges` | Student challenge cards, leaderboard, SCAMPER hints |

---

## Tech Stack

- **Backend**: Python + Flask
- **Frontend**: Vanilla JS + Chart.js + Leaflet.js
- **Maps**: Leaflet + CartoDB dark tile layer (no API key needed)
- **Data**: data.gov.in (real) / mock fallback
- **Styling**: Custom CSS (dark theme matching mockup)

---

## Troubleshooting

**Port already in use?**
```bash
# Change port in app.py last line:
app.run(debug=True, port=5001)
```

**Module not found?**
Make sure your venv is activated (`(venv)` in prompt) and you ran `pip install -r requirements.txt`

**Map not loading?**
Check internet connection — Leaflet loads map tiles from CartoDB CDN.
