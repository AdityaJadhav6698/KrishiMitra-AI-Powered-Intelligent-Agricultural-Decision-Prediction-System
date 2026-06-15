# KrishiMitra_AI

Minimal instructions to run the backend (Flask) and open the frontend.

## Project Overview

KrishiMitra_AI is a Flask-based web app for agriculture predictions and a chat interface. The Flask app serves both backend APIs and frontend templates.

## Prerequisites

- Python 3.8+ (project tested with Python 3.13 in a virtualenv)
- Git (optional)

## Setup (Windows)

Open PowerShell in the project root (where `run.py` and `requirements.txt` are located).

1. Create a virtual environment:

```powershell
python -m venv .venv
```

2. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

(If you configured the repository virtualenv already, use the provided `c:/Users/ayush/Downloads/KrishiMitra_AI/.venv/Scripts/python.exe` prefix.)

## Run the Backend (Flask)

Start the Flask server from the project root:

```powershell
python run.py
```

By default the app runs on http://127.0.0.1:5000/ (port 5000). Open that URL in your browser to access the frontend.

## Frontend

The frontend templates are served by Flask. No separate frontend build step is required — open:

- http://127.0.0.1:5000/ — Home/dashboard
- http://127.0.0.1:5000/chat — Chat interface

(Adjust paths as the app's routes define.)

## Notes & Troubleshooting

- If you encounter import errors, ensure the virtualenv is activated and dependencies installed.
- If TensorFlow or OpenCV install fails on Windows, consult their platform-specific installation guides or install prebuilt wheels.
- To run with a specific Python binary (example):

```powershell
c:/Users/ayush/Downloads/KrishiMitra_AI/.venv/Scripts/python.exe run.py
```

## Files of interest

- `run.py` — project entrypoint that starts the Flask app
- `app/` — application package (routes, models, ml loader)
- `requirements.txt` — Python dependencies

---

If you want, I can now: install dependencies, start the server, or open the app in your default browser.