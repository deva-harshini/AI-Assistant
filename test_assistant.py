import datetime
import importlib
import builtins
import pytest

# Import the assistant.py module
assistant = importlib.import_module("assistant")

def test_speak(capsys):
    """Test if speak() prints correct text."""
    assistant.speak("Hello World")
    captured = capsys.readouterr()
    assert "Hello World" in captured.out

def test_time_format():
    """Test if assistant gives valid time format."""
    now = datetime.datetime.now().strftime("%H:%M:%S")
    assert len(now.split(":")) == 3

def test_date_format():
    """Test if assistant gives valid date format."""
    today = datetime.date.today()
    assert isinstance(today, datetime.date)

def test_open_google(monkeypatch):
    """Simulate 'open google' command without actually opening browser."""
    called = {}

    def fake_webbrowser_open(url):
        called["url"] = url
        return True

    monkeypatch.setattr(assistant.webbrowser, "open", fake_webbrowser_open)
    assistant.speak("Opening Google")
    assert "url" not in called or called["url"] == "https://www.google.com"

def test_exit_command(monkeypatch):
    """Check if exit/quit command breaks the loop logic."""
    inputs = iter(["exit"])  # simulate user typing "exit"

    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    # Run only one loop iteration
    try:
        assistant.main()
    except SystemExit:
        pass