from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.weather_report import get_weather_by_location
from app.models.response import WeatherResponse

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://localhost:62474", "http://127.0.0.1:4200", "http://127.0.0.1:62474"],  # Allow Angular dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/weather/{city}")
async def read_weather(city: str) -> WeatherResponse:
    return await get_weather_by_location(city)