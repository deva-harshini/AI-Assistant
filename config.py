import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Example: store your OpenWeather API key in a .env file
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Default values
DEFAULT_CITY = "Hyderabad"
