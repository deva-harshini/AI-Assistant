import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text: str) -> None:
    """Convert text to speech and print it."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen() -> str:
    """Capture speech input and return recognized text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"You: {query}")
        return query.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return "Sorry, I am unable to connect to the speech service."
