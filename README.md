🤖 NexusAI Chatbot

A modern desktop AI chatbot built using Python + Tkinter, integrated with powerful AI APIs and real-time weather data.

NexusAI provides a smooth chat experience with features like AI responses, weather updates, suggestions, and a clean UI.

✨ Features

🚀 AI Chat System

Supports Groq / OpenAI APIs
Context-aware conversations
Fast and intelligent responses

🌦️ Weather Integration

Get real-time weather by city
Displays temperature, humidity, wind, and conditions

💡 Smart Suggestions

Quick buttons for:
Weather
Jokes
AI Trends

🎨 Modern UI

Clean Tkinter interface
Chat timestamps
Scrollable chat window

⚡ Multithreading

Smooth UI without freezing
Background API calls
🖥️ Preview
NexusAI
--------------------------
You (10:30)
What is AI?

NexusAI (10:30)
Artificial Intelligence (AI) refers to...
📂 Project Structure
NexusAI/
│
├── main.py          # Main chatbot application
├── README.md        # Project documentation
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/NexusAI.git
cd NexusAI
2️⃣ Install Requirements

(No external libraries needed if using standard Python)

Ensure Python 3.8+ is installed.

🔑 API Setup
👉 AI API Key

Replace this in the code:

API_KEY = "your_api_key_here"

Supported:

Groq (gsk_...)
OpenAI (sk-...)
👉 Weather API Key

Replace inside get_weather():

weather_api = "your_openweather_api_key"

Get it from:
👉 https://openweathermap.org/api

▶️ Run the Application
python main.py
🧠 How It Works
🔹 AI Response Flow
User enters message
Message stored in history
Sent to AI API (Groq/OpenAI)
Response displayed in chat
🔹 Weather Flow
Click Weather button
Enter city name
Fetch data from OpenWeather API
Display formatted weather info
🛠️ Technologies Used
🐍 Python
🖼️ Tkinter (GUI)
🌐 REST APIs
⚙️ Threading
📡 OpenWeather API
🤖 Groq / OpenAI API
🔥 Future Improvements
🎤 Voice assistant integration
🌙 Dark mode toggle
💾 Chat history saving
📱 Mobile app version (Kivy)
🤖 Custom AI personality modes
⚠️ Security Note

🚨 Do NOT expose your API keys publicly

Use environment variables in production
Never push keys to GitHub
👨‍💻 Author

NexusAI Project by You 🚀

⭐ Support

If you like this project:

⭐ Star the repo
🍴 Fork it
🛠️ Improve it
💬 Example Commands
"Tell me a joke"
"What are AI trends?"
"Weather" → enter city
"Explain machine learning"