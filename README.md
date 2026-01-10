# 🌦️ AI-Integrated Weather Application

A **production-ready AI-powered Weather Application** built using **FastAPI (Backend)** and **Angular (Frontend)**. The application fetches real-time weather data and uses an AI layer to generate **human-like insights, recommendations, and alerts** based on current weather conditions.

---

## 🚀 Features

* 🌍 Real-time weather data by city
* 🤖 AI-generated weather insights & advice
* ⚡ FastAPI backend with clean architecture
* 🖥️ Angular frontend with modular structure
* 🔄 Async API calls for high performance
* 🧱 Scalable & interview-ready project structure

---

## 🛠️ Tech Stack

### Backend

* **FastAPI** – High-performance Python web framework
* **Uvicorn** – ASGI server
* **HTTPX** – Async HTTP client
* **Pydantic** – Data validation
* **Python-dotenv** – Environment management

### Frontend

* **Angular (v17+)**
* **TypeScript**
* **RxJS**
* **HTML / CSS**

### External Services

* **OpenWeatherMap API** (or similar)

---

## 🏗️ Project Architecture

```
ai-weather-app/
│
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API routes
│   │   ├── services/        # Business & AI logic
│   │   ├── models/          # Pydantic models
│   │   ├── core/            # Config & settings
│   │   └── main.py          # FastAPI entry point
│   └── requirements.txt
│
├── frontend/
│   ├── src/app/
│   │   ├── core/            # Core services
│   │   ├── modules/weather/ # Weather module
│   │   └── shared/          # Reusable components
│
├── docs/
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Backend Setup (FastAPI)

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Environment Variables

Create a `.env` file in `backend/`:

```env
WEATHER_API_KEY=your_api_key_here
```

### 4️⃣ Run Backend Server

```bash
uvicorn app.main:app --reload
```

Backend will be live at:
👉 `http://localhost:8000`

API Docs:
👉 `http://localhost:8000/docs`

---

## 🖥️ Frontend Setup (Angular)

### 1️⃣ Install Dependencies

```bash
cd frontend
npm install
```

### 2️⃣ Run Angular App

```bash
ng serve
```

Frontend will be live at:
👉 `http://localhost:4200`

---

## 🤖 AI Logic (Current)

The AI layer currently uses **rule-based intelligence** to:

* Suggest clothing
* Warn about extreme weather
* Give general daily advice

Example:

> "Very hot day. Stay hydrated and avoid outdoor activities."

🔮 **Future Upgrades**:

* LLM-based weather summaries
* ML-based weather pattern analysis
* Voice-based weather assistant

---

## 📌 API Example

**GET** `/weather/{city}`

Response:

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

---

## 💼 Interview Value

You can confidently say:

> "I built a full-stack AI-integrated weather application using FastAPI and Angular with a clean, scalable architecture and AI-driven insights."

---

## 📈 Future Enhancements

* 🔐 User authentication
* 📊 Weather analytics dashboard
* ☁️ Cloud deployment (AWS / Azure / Railway)
* 🧠 LLM integration for smart summaries

---

## 👨‍💻 Author

**Ambuj Kumar**
Software Engineer

* LinkedIn: [https://www.linkedin.com/in/ambuj-kumar-3b5345197/](https://www.linkedin.com/in/ambuj-kumar-3b5345197/)
* Instagram: [https://www.instagram.com/a.devs_11/](https://www.instagram.com/a.devs_11/)

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub and feel free to contribute!

Happy Coding 🚀
