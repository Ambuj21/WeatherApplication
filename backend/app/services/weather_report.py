import httpx
from app.core.config import WEATHER_API_KEY, WEATHER_API_URL
from cachetools import TTLCache
from starlette.responses import JSONResponse as json_response
from app.core.logging import logger
from app.models.response import WeatherResponse

# Cache: maxsize=100 items, ttl=1800 seconds (30 minutes)
weather_cache = TTLCache(maxsize=100, ttl=1800)
result = {}

async def get_weather_by_location(city: str) -> WeatherResponse:
    city_lower = city.lower()

    # Return cached data if available
    if city_lower in weather_cache:
        logger.info(f"Returning cached weather data for {city}.")
        response = WeatherResponse(
            success=True,
            data=weather_cache[city_lower]
        )
        return response

    # Geocode the city to get latitude and longitude
    geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    async with httpx.AsyncClient() as client:
        geo_response = await client.get(geocode_url)
        if geo_response.status_code != 200:
            logger.error(f"Failed to geocode city {city}: {geo_response.text}")
            return WeatherResponse(success=False, data={"error": "City not found"})
        
        geo_data = geo_response.json()
        if not geo_data.get("results"):
            logger.error(f"No geocoding results for {city}")
            return WeatherResponse(success=False, data={"error": "City not found"})
        
        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

    url = f"{WEATHER_API_URL}?latitude={lat}&longitude={lon}&hourly=temperature_2m&timezone=auto"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        logger.info(f"Weather API called for {city} (lat: {lat}, lon: {lon}): {response.status_code}")
        
        if response.status_code != 200:
            logger.error(f"Failed to fetch weather data for {city}: {response.text}")
            return WeatherResponse(success=False, data={"error": "Failed to fetch weather"})
            
        weather_data = response.json()
        weather_cache[city_lower] = weather_data
        logger.info(f"Weather data for {city} cached.")
        return WeatherResponse(success=True, data=weather_data)
