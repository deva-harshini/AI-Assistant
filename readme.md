# Python AI Assistant 🤖
A simple voice-controlled AI Assistant built in Python that can respond to commands, tell time/date, fetch weather, and open websites.  

---

## 🏷️ Badges
![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)  
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)  
![Build](https://img.shields.io/badge/Build-Passing-brightgreen.svg)  
![Contributions](https://img.shields.io/badge/Contributions-Welcome-orange.svg)  

---

## 🎥 Demo
![Demo GIF](demo.gif)  
*(Add your screen recording or GIF here. You can record with OBS or ScreenToGif.)*  

👉 Quick Demo: *(If hosted, paste link here. Example: YouTube demo video)*  

---

## ✨ Features / Highlights
- 🕒 Tells the current time and date  
- 🌦 Gives live weather updates (via OpenWeather API)  
- 🌐 Opens websites like Google  
- 🔊 Text-to-Speech responses  
- 🎙 Listens to voice commands (via SpeechRecognition)  
- 📈 Easily extensible with new commands (Wikipedia, ChatGPT, etc.)  

---

## 🛠 Tech Stack
- **Python 3.9+**  
- **Libraries:** `pyttsx3`, `SpeechRecognition`, `pyaudio`, `requests`  
- **API:** [OpenWeather API](https://openweathermap.org/appid)  

---

## ⚙️ Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/YOUR_USERNAME/Python-AI-Assistant.git
cd Python-AI-Assistant
pip install -r requirements.txt

🔧 Configuration
Create a .env file (or rename .env.example):

OPENWEATHER_API_KEY=your_api_key_here
Get your API key from OpenWeather.

For GitHub secrets (if automating CI/CD), add:

OPENWEATHER_API_KEY

🧪 Tests & CI
Run basic tests:


pytest tests/

🤝 Contributing
Contributions are welcome!

Fork this repo

Create your feature branch (git checkout -b feature-name)

Commit your changes (git commit -m "Add feature")

Push to the branch (git push origin feature-name)

Open a Pull Request

📜 License
This project is licensed under the MIT License – see the LICENSE file for details.

📬 Contact
👩 Author: Harshini
📧 Email: your_email@example.com
🔗 GitHub: yourusername

📚 What I Learned / Next Steps
What I learned:

How to integrate speech recognition and text-to-speech in Python

How to use APIs (OpenWeather) in a real project

How to structure and document a Python project

Next steps:

Add Wikipedia search integration

Add ChatGPT API support for smarter responses

Build a GUI version with Tkinter or PyQt

Deploy as a desktop app