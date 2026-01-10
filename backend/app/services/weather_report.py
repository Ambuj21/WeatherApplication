import httpx
from app.core.config import WEATHER_API_KEY, WEATHER_API_URL
from cachetools import TTLCache
from starlette.responses import JSONResponse as json_response
from app.core.logging import logger
from app.models.response import WeatherResponse

# Cache: maxsize=100 items, ttl=1800 seconds (30 minutes)
weather_cache = TTLCache(maxsize=100, ttl=1800)
result = {}

async def get_weather_by_city(city: str, WeatherResponse=WeatherResponse):
    city_lower = city.lower()

    # Return cached data if available
    if city_lower in weather_cache:
        logger.info(f"Returning cached weather data for {city}.")
        response = WeatherResponse(
            success=True,
            data=weather_cache[city_lower]
        )
        return response

    url = f"{WEATHER_API_URL}?q={city}&appid={WEATHER_API_KEY}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        logger.info(f"Weather response api called for {city}")
        
        if response.status_code != 200:
            logger.error(f"Failed to fetch weather data for {city}: {response.text}")
            
        if response.status_code == 200:
            weather_cache[city_lower] = response.json()
            response = WeatherResponse(
                success=True,
                data=weather_cache[city_lower]
            )
            logger.info(f"Weather data for {city} cached.")
            return response
