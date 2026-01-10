# backend/app/core/logger.py
import logging
from logging.handlers import RotatingFileHandler

# Create logger
logger = logging.getLogger("weather_app")
logger.setLevel(logging.INFO)  # Set default logging level

# File handler (rotates file after it reaches 5 MB, keep 3 backups)
file_handler = RotatingFileHandler("weather_app.log", maxBytes=5*1024*1024, backupCount=3)
file_handler.setLevel(logging.INFO)

# Log format
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)

# Add handler to logger
logger.addHandler(file_handler)
