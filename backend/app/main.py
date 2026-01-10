from fastapi import FastAPI
from app.services.weather_report import get_weather_by_city
from app.models.response import WeatherResponse

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/weather/{city}")
async def read_weather(city: str) -> WeatherResponse:
    return await get_weather_by_city(city)