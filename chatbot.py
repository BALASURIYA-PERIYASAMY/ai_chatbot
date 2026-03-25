import threading
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import json
import urllib.request
import urllib.error
import urllib.parse

API_KEY = "ENTER_YOUR_API"

SYSTEM_PROMPT = (
    "You are NexusAI, a friendly and helpful AI assistant. "
    "Give clear, concise answers in plain text."
)

def call_ai(api_key, messages):
    provider = detect_provider(api_key)
    
    if provider == "groq":
        url = "https://api.groq.com/openai/v1/chat/completions"
        model = "llama-3.1-8b-instant"
    else:
        url = "https://api.openai.com/v1/chat/completions"
        model = "gpt-4o-mini"

    api_msgs = [{"role": "system", "content": SYSTEM_PROMPT}]

    for m in messages:
        role = "assistant" if m["role"] == "model" else m["role"]
        api_msgs.append({"role": role, "content": m["content"]})

    payload = json.dumps({
        "model": model,
        "messages": api_msgs,
        "max_tokens": 1024
    }).encode()

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "NexusAI"
    }

    req = urllib.request.Request(url, data=payload, headers=headers)

    with urllib.request.urlopen(req, timeout=60) as resp:
        result = json.loads(resp.read().decode())

    return result["choices"][0]["message"]["content"]


def get_weather(city: str):
    try:
        weather_api = "915ff1cdb0ad1bcd95404a523e274dcb"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={urllib.parse.quote(city)}&appid={weather_api}&units=metric"
        req = urllib.request.Request(url, headers={"User-Agent": "NexusAI"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
        name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]
        desc = data["weather"][0]["description"].title()
        return (
            f"Weather in {name}, {country}\n\n"
            f"Condition : {desc}\n"
            f"Temperature : {temp}°C\n"
            f"Humidity : {humidity}%\n"
            f"Wind Speed : {wind} m/s"
        )
    except Exception:
        return "Sorry, I could not fetch the weather."


def detect_provider(api_key: str) -> str:
    key = api_key.strip()
    if key.startswith("gsk_"):
        return "groq"
    elif key.startswith("sk-"):
        return "openai"
    elif key.startswith("AIza"):
        return "gemini"
    return "groq"

class ChatApp:

    def __init__(self, root):
        self.root = root
        self.history = []
        self.waiting_for_weather_city = False
        root.title("NexusAI Chatbot")
        root.geometry("600x700")
        root.configure(bg="white")
        header = tk.Frame(root, bg="#f0f0f5")
        header.pack(fill="x")
        tk.Label(header,
                 text="NexusAI",
                 font=("Segoe UI", 16, "bold"),
                 fg="#e94560",
                 bg="#f0f0f5").pack(side="left", padx=10, pady=10)
        new_btn = tk.Button(header,
                            text="New Chat",
                            bg="#e94560",
                            fg="white",
                            command=self.clear_chat)
        new_btn.pack(side="right", padx=10)
        self.chat = scrolledtext.ScrolledText(root,
                                              wrap="word",
                                              state="disabled",
                                              font=("Segoe UI", 11))
        self.chat.pack(fill="both", expand=True, padx=10, pady=10)
        suggestion_frame = tk.Frame(root)
        suggestion_frame.pack()
        weather_btn = tk.Button(
            suggestion_frame,
            text="Weather",
            command=self.ask_weather_city)
        weather_btn.pack(side="left", padx=5)
        joke_btn = tk.Button(
            suggestion_frame,
            text="Joke",
            command=lambda: self.send_suggestion("Tell me a joke"))
        joke_btn.pack(side="left", padx=5)
        ai_btn = tk.Button(
            suggestion_frame,
            text="AI Trends",
            command=lambda: self.send_suggestion("What are the latest AI trends?"))
        ai_btn.pack(side="left", padx=5)
        input_frame = tk.Frame(root)
        input_frame.pack(fill="x", pady=10)
        self.entry = tk.Entry(input_frame,
                              font=("Segoe UI", 12))
        self.entry.pack(side="left", fill="x", expand=True, padx=10)
        self.entry.bind("<Return>", lambda e: self.send())
        send_btn = tk.Button(input_frame,
                             text="Send",
                             bg="#e94560",
                             fg="white",
                             command=self.send)
        send_btn.pack(side="right", padx=10)
        self.append_ai("Hello! I'm NexusAI. How can I help you?")

    def append_user(self, text):
        self.chat.config(state="normal")
        time = datetime.now().strftime("%H:%M")
        self.chat.insert("end", f"\nYou ({time})\n{text}\n")
        self.chat.config(state="disabled")
        self.chat.see("end")

    def append_ai(self, text):
        self.chat.config(state="normal")
        time = datetime.now().strftime("%H:%M")
        self.chat.insert("end", f"\nNexusAI ({time})\n{text}\n")
        self.chat.config(state="disabled")
        self.chat.see("end")

    def ask_weather_city(self):
        self.waiting_for_weather_city = True
        self.append_ai("Please enter the city name.")

    def send_suggestion(self, text):
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
        self.send()

    def send(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.append_user(text)

        if self.waiting_for_weather_city:
            self.waiting_for_weather_city = False
            weather = get_weather(text)
            self.append_ai(weather)
            return
        self.history.append({"role": "user", "content": text})
        threading.Thread(target=self.get_reply).start()

    def get_reply(self):
        reply = call_ai(API_KEY, self.history)
        self.history.append({"role": "model", "content": reply})
        self.root.after(0, lambda: self.append_ai(reply))

    def clear_chat(self):
        self.history.clear()
        self.chat.config(state="normal")
        self.chat.delete("1.0", "end")
        self.chat.config(state="disabled")
        self.append_ai("Hello! I'm NexusAI. How can I help you?")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()
