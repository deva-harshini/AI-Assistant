import os
import time
import threading
from dotenv import load_dotenv
import speech_recognition as sr
import pyttsx3
from commands import handle_command, list_commands

load_dotenv()

class Assistant:
    def __init__(self, voice_rate=160, voice_volume=1.0):
        # speech engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', voice_rate)
        self.engine.setProperty('volume', voice_volume)

        # speech recognizer
        self.recognizer = sr.Recognizer()
        self.microphone = None
        try:
            self.microphone = sr.Microphone()
        except Exception:
            # Microphone may be unavailable - we will fall back to text-only mode
            self.microphone = None

        self.running = True
        self.wake_words = ("hey assistant", "hello assistant", "assistant", "jarvis")  # optional

    # speak (prints + tts)
    def speak(self, text, block=True):
        print(f"Assistant: {text}")
        self.engine.say(text)
        if block:
            self.engine.runAndWait()
        else:
            # run TTS in separate thread if non-blocking
            threading.Thread(target=self.engine.runAndWait, daemon=True).start()

    # text command input
    def input_text(self, prompt="You: "):
        try:
            return input(prompt)
        except EOFError:
            return ""

    # listen via microphone
    def listen(self, timeout=5, phrase_time_limit=8):
        if not self.microphone:
            return ""
        with self.microphone as source:
            print("Listening... (say 'exit' to quit or press Ctrl+C)")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            except sr.WaitTimeoutError:
                return ""
        try:
            query = self.recognizer.recognize_google(audio, language="en-IN")
            print("You (voice):", query)
            return query
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            print(f"[Speech API error] {e}")
            return ""

    # main interactive loop
    def start(self):
        self.speak("Hello! I am your Python AI assistant. Type 'help' to see available commands. Say 'voice' to toggle voice mode.")
        voice_mode = False

        while self.running:
            if voice_mode and self.microphone:
                query = self.listen()
                if not query:
                    # If no speech detected, fallback to text prompt
                    query = self.input_text()
            else:
                query = self.input_text()

            if not query:
                continue

            query = query.strip()

            # special local commands
            if query.lower() in ("exit", "quit", "bye", "goodbye"):
                self.speak("Goodbye! Have a nice day.")
                self.running = False
                break

            if query.lower() == "voice":
                if self.microphone:
                    voice_mode = not voice_mode
                    self.speak(f"Voice mode {'enabled' if voice_mode else 'disabled'}.")
                else:
                    self.speak("No microphone available on this machine. Falling back to text mode.")
                continue

            if query.lower() in ("help", "commands"):
                self.speak("Available commands:")
                for name, desc in list_commands().items():
                    print(f" - {name}: {desc}")
                continue

            # pass to command handler
            response, should_speak, should_exit = handle_command(query)
            if response:
                if should_speak:
                    self.speak(response)
                else:
                    print(response)

            if should_exit:
                self.speak("Exiting. Bye.")
                self.running = False
                break

        # cleanup
        try:
            self.engine.stop()
        except Exception:
            pass
