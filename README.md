# VoxControl 🎙️🤖

VoxControl is a lightweight, hands-free Python voice assistant designed to help you navigate the web and control your desktop using just your voice. Whether you want to search Google, watch YouTube, or scroll through long articles while relaxing, VoxControl has you covered.

## ✨ Features

* **Voice Activated:** Listens for custom wake words ("hey", "ai", "wake up") to trigger actions.
* **Web Navigation:** Instantly opens Google or YouTube in your default browser.
* **Hands-Free Scrolling:** Uses background threads to continuously scroll pages up or down via voice commands until you tell it to stop.
* **Text-to-Speech:** Responds dynamically with quirky and fun audio feedback.

## 🛠️ Prerequisites & Installation

Before running the project, you need to install the required Python dependencies. 

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/VoxControl.git](https://github.com/YOUR_USERNAME/VoxControl.git)
   cd VoxControl

#Install the required packages:Bashpip install pyautogui SpeechRecognition pyttsx3 adodbapi
pip install pyautogui SpeechRecognition pyttsx3 adodbapi

Note: On Linux, you may also need to install pyaudio and development tools for audio recognition.

🚀 How to UseRun the script:
```Bash
python main.py
Wait until you hear "Assistant started".Wake up the assistant by saying: "Hey", "AI", or "Wake up".
Give one of the supported commands!
🗣️ Supported Voice CommandsCommandAction"hello" or "hi"Greets you back with a random personality phrase.
"time"Tells you the current time."google"Opens Google in your default web browser."youtube"Opens YouTube.
"scroll down"Starts continuously scrolling down your active window."scroll up"Starts continuously scrolling up your active window.
"stop scrolling"Stops the scrolling action."exit"Puts the assistant back into sleep mode.

#🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to help expand the assistant's capabilities.
