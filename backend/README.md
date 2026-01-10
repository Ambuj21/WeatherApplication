# AI Weather Application – Backend

This is the FastAPI backend for the AI-Integrated Weather Application.
It handles external weather API calls, processes data, applies AI-based logic, and exposes REST APIs consumed by the Angular frontend.

## Tech Stack

* Python 3.10+
* FastAPI
* Uvicorn
* HTTPX
* Pydantic
* Python-dotenv

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
WEATHER_API_KEY=your_weather_api_key_here
```

## Run Server

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```
http://localhost:8000
```

API Docs:

```
http://localhost:8000/docs
```

## API Endpoint

```
GET /weather/{city}
```

## Sample Response

```json
{
  "city": "Delhi",
  "weather": {
    "temp": 34,
    "humidity": 70
  },
  "ai_advice": "Hot and humid day. Stay hydrated."
}
```

## AI Logic

Uses rule-based AI to analyze weather data and generate human-readable recommendations.
Designed to be easily upgradeable to LLM-based or ML-driven solutions.

## Purpose

Demonstrates clean FastAPI architecture, async API integration, and AI-ready backend design.
