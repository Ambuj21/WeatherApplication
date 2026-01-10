from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Access variables
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
WEATHER_API_URL = os.getenv("WEATHER_API_URL")
DEBUG = os.getenv("DEBUG", "False") == "True"
