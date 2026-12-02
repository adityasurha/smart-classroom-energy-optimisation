# Smart Classroom Energy Optimisation

EcoCampus / SmartCampus is a classroom energy-monitoring prototype built with Python Flask, HTML, CSS, and JavaScript.

## Current features

- Dashboard for room occupancy, temperature, light level, power, energy, and device states
- Simulated sensor readings from a Flask API
- Rules that turn lights and fans off for vacant rooms, use lights below a light reading of 500, and enable fans at 28°C or above
- Dashboard refresh every 10 seconds
- POST endpoint for submitting sensor fields

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python3 backend/app.py
```

On Windows, activate with `.venv\Scripts\activate` instead. Open `dashboard/index.html` in a browser while the backend runs on http://127.0.0.1:5000.

## Project structure

- `backend/`: Flask API and dependencies
- `dashboard/`: HTML, CSS, and JavaScript interface
- `esp32/`: placeholder for future hardware integration

## Prototype limitations

GET requests currently simulate temperature and light readings, overwriting those submitted through POST. Energy-today and estimated savings are sample values, not measured results. State is held in memory and resets when the backend restarts. ESP32 firmware, persistent storage, and physical device control are planned but are not implemented. The backend runs in Flask development mode for local demonstrations.

## API

- `GET /api/sensor-data`: simulated readings and calculated device states
- `POST /api/sensor-data`: accepts room, occupancy, temperature, light, power, and energy_today fields

No open-source license has been assigned.
