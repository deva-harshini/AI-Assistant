import os
import requests
from dotenv import load_dotenv
load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather_for_city(city_name: str) -> str:
    if not OPENWEATHER_API_KEY:
        raise Exception("OpenWeather API key not configured (OPENWEATHER_API_KEY in .env).")
    base = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }
    r = requests.get(base, params=params, timeout=10)
    if r.status_code != 200:
        raise Exception(f"API responded with {r.status_code}: {r.text}")
    data = r.json()
    desc = data["weather"][0]["description"].capitalize()
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    return f"Weather in {city_name}: {desc}. Temperature: {temp}°C (feels like {feels}°C). Humidity: {humidity}%. Wind speed: {wind} m/s."
    def start(self):
        self.speak("Hello! How can I assist you today?")
        while self.running:
            # Listen for voice input if microphone is available
            query = ""
            if self.microphone:
                query = self.listen()
                # Check for wake words (optional)
                if query and not any(wake_word in query.lower() for wake_word in self.wake_words):
                    query = ""  # Ignore if no wake word detected

            # If no voice input, fallback to text input
            if not query:
                query = self.input_text()

            if not query:
                continue  # empty input, restart loop

            # Handle exit command
            if query.strip().lower() in ("exit", "quit", "stop", "bye"):
                self.speak("Goodbye!", block=True)
                self.running = False
                break

            # Process command
            response, should_speak, should_exit = handle_command(query)
            if response:
                self.speak(response, block=should_speak)
            if should_exit:
                self.running = False