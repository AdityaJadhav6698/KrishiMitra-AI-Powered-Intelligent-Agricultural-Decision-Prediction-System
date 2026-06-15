


# KrishiMitra_AI

Minimal instructions to run the backend (Flask) and open the frontend.

## Project Overview

KrishiMitra_AI is a Flask-based web app for agriculture predictions and a chat interface. The Flask app serves both backend APIs and frontend templates.

KrishiMitra AI
AI Powered Intelligent Agricultural Decision & Prediction System
Project by Aditya Dwarkanath Jadhav TY VIT Pune

Abstract

KrishMitra AI is an advanced smart farming platform that uses Artificial Intelligence, Machine Learning, Computer Vision and Data Analytics to support farmers in making accurate agricultural decisions. The system provides crop recommendation, yield prediction, disease detection, fertilizer guidance, irrigation optimization and market price forecasting.
Problem Statement
Modern agriculture faces major challenges due to unpredictable climate conditions, inefficient resource utilization, crop diseases, fluctuating market prices, and lack of data-driven decision-making tools. Farmers often depend on traditional farming practices and past experience while selecting crops, applying fertilizers, managing irrigation, and deciding when to sell their produce. This results in reduced productivity, excessive resource consumption, crop losses, and lower profitability.
There is a need for an intelligent agricultural system that can analyze multiple factors such as soil health, environmental conditions, weather patterns, crop diseases, and market trends to provide accurate, real-time recommendations for farmers.
The objective is to develop an AI-powered Smart Agricultural Decision Support System that uses Machine Learning, Computer Vision, and Data Analytics to predict suitable crops, estimate yield, detect plant diseases, recommend fertilizers, optimize irrigation, and forecast market prices. The system aims to create a digital intelligence platform that enables farmers to make smarter decisions, improve crop productivity, minimize losses, conserve resources, and maximize overall farm profitability.

Proposed Solution
KrishMitra AI creates an intelligent farming assistant that analyzes soil parameters, weather conditions, crop images and market trends to provide personalized recommendations throughout the farming lifecycle.


Objectives
- Increase agricultural productivity
- Reduce crop losses
- Optimize water and fertilizer usage
- Improve farmer income
- Enable precision farming using AI


System Modules
1. AI Crop Recommendation System
2. Crop Yield Prediction
3. Plant Disease Detection using CNN
4. Fertilizer Recommendation System
5. Smart Irrigation Prediction
6. Market Price Forecasting
7. Farmer AI Chat Assistant
8. Analytics Dashboard


Machine Learning Implementation
Random Forest Classifier is used for crop recommendation. Random Forest Regression predicts yield. CNN models analyze plant images for disease detection. LSTM/Regression models forecast market prices.


Technology Stack
Frontend: HTML5, CSS3, JavaScript, Bootstrap
Backend: Python Flask
Database: SQLite
ML Libraries: scikit-learn, TensorFlow, OpenCV, pandas, numpy
Visualization: Chart.js, matplotlib


Architecture
User Interface -> Flask REST API -> AI Prediction Engine -> ML Models -> Database -> Analytics Dashboard
Innovation
Unlike normal crop prediction applications, KrishMitra AI provides a complete farm intelligence ecosystem from sowing decisions to selling strategy.


Future Scope
Mobile application, IoT sensor integration, satellite image analysis, drone monitoring and multilingual voice assistant.
Conclusion
KrishMitra AI represents a next-generation AgriTech solution that combines modern AI technologies with agriculture to create sustainable and profitable farming. 
 

 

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
