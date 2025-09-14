import webbrowser
import datetime
import wikipedia
import requests
import os
import json
from dotenv import load_dotenv
from weather_helper import get_weather_for_city
import smtplib
from email.message import EmailMessage
import openai

load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY

# Simple registry of commands and descriptions
def list_commands():
    return {
        "time": "Tells the current time",
        "date": "Tells today's date",
        "open <site>": "Open a website in browser (example: open youtube)",
        "search <query>": "Performs a web search",
        "wiki <topic>": "Fetches summary from Wikipedia",
        "weather <city>": "Gets weather for a city (requires OPENWEATHER_API_KEY in .env)",
        "say <text>": "Assistant repeats the text (TTS)",
        "send email": "Send an email (interactive fields; requires EMAIL_* in .env)",
        "chat <prompt>": "Chat with OpenAI (optional, requires OPENAI_API_KEY)",
        "play <path or url>": "Play an audio file (local) using playsound",
        "exit": "Exit the assistant"
    }

# Main handler returns (response_text, should_speak_bool, should_exit_bool)
def handle_command(text: str):
    text = text.strip()
    lower = text.lower()

    # Time
    if lower == "time" or " time " in f" {lower} ":
        now = datetime.datetime.now().strftime("%I:%M %p")
        return (f"The current time is {now}.", True, False)

    # Date
    if lower == "date" or "date" in lower:
        today = datetime.date.today().strftime("%A, %B %d, %Y")
        return (f"Today is {today}.", True, False)

    # Open website
    if lower.startswith("open "):
        site = text[5:].strip()
        url = convert_to_url(site)
        try:
            webbrowser.open(url)
            return (f"Opening {url}", True, False)
        except Exception as e:
            return (f"Failed to open {url}: {e}", True, False)

    # Search
    if lower.startswith("search "):
        query = text[7:].strip()
        url = f"https://www.google.com/search?q={requests.utils.requote_uri(query)}"
        webbrowser.open(url)
        return (f"Searching Google for {query}", True, False)

    # Wikipedia
    if lower.startswith("wiki ") or lower.startswith("wikipedia "):
        topic = text.split(" ", 1)[1]
        try:
            summary = wikipedia.summary(topic, sentences=2, auto_suggest=True, redirect=True)
            return (summary, True, False)
        except wikipedia.exceptions.DisambiguationError as e:
            options = e.options[:5]
            return (f"Topic is ambiguous. Options include: {', '.join(options)}", True, False)
        except Exception as e:
            return (f"No Wikipedia entry found for '{topic}'. ({e})", True, False)

    # Weather
    if lower.startswith("weather "):
        city = text.split(" ", 1)[1]
        try:
            weather_text = get_weather_for_city(city)
            return (weather_text, True, False)
        except Exception as e:
            return (f"Could not fetch weather: {e}", True, False)

    # Say/repeat
    if lower.startswith("say "):
        to_say = text[4:].strip()
        return (to_say, True, False)

    # Play audio (local file)
    if lower.startswith("play "):
        path = text.split(" ", 1)[1]
        try:
            from playsound import playsound
            playsound(path)
            return (f"Playing {path}", False, False)
        except Exception as e:
            return (f"Could not play {path}: {e}", True, False)

    # Send email (interactive)
    if lower == "send email":
        email_resp = interactive_send_email()
        return (email_resp, True, False)

    # Chat via OpenAI (optional)
    if lower.startswith("chat "):
        prompt = text.split(" ", 1)[1]
        if not OPENAI_KEY:
            return ("OpenAI API key not configured. Set OPENAI_API_KEY in .env", True, False)
        try:
            reply = openai_chat(prompt)
            return (reply, True, False)
        except Exception as e:
            return (f"OpenAI error: {e}", True, False)

    # default fallback
    return (f"Sorry, I don't understand '{text}'. Type 'help' to see commands.", True, False)


# Utility helpers
def convert_to_url(site_name):
    site_name = site_name.strip()
    # if it already looks like a URL, return as is
    if site_name.startswith("http://") or site_name.startswith("https://"):
        return site_name
    # common sites quick map
    common = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com",
        "stack overflow": "https://stackoverflow.com",
        "stackoverflow": "https://stackoverflow.com"
    }
    key = site_name.lower()
    if key in common:
        return common[key]
    # else attempt to build
    if "." in site_name:
        return "https://" + site_name
    return f"https://www.{site_name}.com"

# Interactive email sender (basic)
def interactive_send_email():
    EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
    EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")
    if not EMAIL_ADDRESS or not EMAIL_APP_PASSWORD:
        return "Email credentials not set. Set EMAIL_ADDRESS and EMAIL_APP_PASSWORD in .env."

    print("Preparing to send email. Type recipient email address:")
    to = input("To: ").strip()
    subject = input("Subject: ").strip()
    body = input("Body: ").strip()
    # build message
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to
    msg.set_content(body)

    # attempt to send via SMTP (Gmail example)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
            smtp.send_message(msg)
        return "Email sent successfully."
    except Exception as e:
        return f"Failed to send email: {e}"

# OpenAI chat helper (simple)
def openai_chat(prompt, model="gpt-4o-mini" if hasattr(openai, "ChatCompletion") else "gpt-3.5-turbo"):
    # Simple chat using ChatCompletion v1 style
    # Note: openai python library usage may vary — adapt to your installed library version.
    # This example uses the ChatCompletion API.
    resp = openai.ChatCompletion.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=300,
        n=1,
        temperature=0.7,
    )
    text = resp["choices"][0]["message"]["content"].strip()
    return text
