
import webbrowser
import os
import datetime
import subprocess
import json
import requests
from pathlib import Path


class Ira:
    def get_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        return now.strftime("%I:%M %p")

    def get_date(self):
        """Get current date"""
        now = datetime.datetime.now()
        return now.strftime("%B %d, %Y")

    def open_website(self, query):
        """Open a website"""
        sites = {
            "youtube": "https://youtube.com",
            "google": "https://google.com",
            "github": "https://github.com",
            "reddit": "https://reddit.com",
            "facebook": "https://facebook.com",
            "twitter": "https://twitter.com",
            "instagram": "https://instagram.com"
        }

        for site, url in sites.items():
            if site in query:
                webbrowser.open(url)
                self.speak(f"Opening {site}")
                return True

        if "search" in query:
            search_term = query.replace(
                "search", "").replace("for", "").strip()
            webbrowser.open(f"https://google.com/search?q={search_term}")
            self.speak(f"Searching for {search_term}")
            return True

        return False

    def set_reminder(self, query):
        """Set a reminder"""
        self.speak("What should I remind you about?")
        reminder_text = self.listen()
        if reminder_text:
            self.speak("For when? In how many minutes?")
            try:
                minutes = int(self.listen())
                reminder_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
                self.settings["reminders"].append({
                    "text": reminder_text,
                    "time": reminder_time.timestamp()
                })
                self.save_settings()
                self.speak(
                    f"Reminder set for {reminder_text} in {minutes} minutes")
            except:
                self.speak("Sorry, I didn't catch the time")

    def check_reminders(self):
        """Check and notify reminders"""
        now = datetime.datetime.now().timestamp()
        for reminder in self.settings["reminders"][:]:
            if reminder["time"] <= now:
                self.speak(f"Reminder: {reminder['text']}")
                self.settings["reminders"].remove(reminder)
                self.save_settings()

    def system_commands(self, query):
        """Execute system commands"""
        if "shutdown" in query and "computer" in query:
            self.speak("Shutting down system")
            if os.name == 'nt':  # Windows
                os.system("shutdown /s /t 5")
            else:  # Linux/Mac
                os.system("shutdown -h +1")
            return True

        elif "restart" in query:
            self.speak("Restarting system")
            if os.name == 'nt':
                os.system("shutdown /r /t 5")
            else:
                os.system("reboot")
            return True

        elif "lock" in query:
            if os.name == 'nt':
                os.system("rundll32.exe user32.dll,LockWorkStation")
            else:
                os.system("gnome-screensaver-command -l")
            self.speak("System locked")
            return True

        return False

    def process_command(self, command):
        """Main command processor"""
        if not command:
            return

        # Basic commands
        if "time" in command:
            self.speak(f"The time is {self.get_time()}")

        elif "date" in command or "day" in command:
            self.speak(f"Today is {self.get_date()}")

        elif "open" in command:
            if not self.open_website(command):
                self.speak("I don't know that website")

        elif "search" in command:
            self.open_website(command)

        elif "reminder" in command or "remind" in command:
            self.set_reminder(command)

        elif "shutdown" in command or "restart" in command or "lock" in command:
            self.system_commands(command)

        elif "note" in command or "remember" in command:
            self.take_note(command)

        elif "weather" in command:
            self.get_weather()

        elif "stop" in command or "quit" in command or "exit" in command:
            self.speak(f"Goodbye! Have a great day.")
            return False

        elif "hello" in command or "hi" in command:
            self.speak(f"Hello! How can I help you today?")

        else:
            self.speak("I didn't understand that command")

        return True

    def take_note(self, query):
        """Take a quick note"""
        self.speak("What would you like me to remember?")
        note = self.listen()
        if note:
            with open("ira_notes.txt", "a") as f:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                f.write(f"[{timestamp}] {note}\n")
            self.speak("Note saved")

    def get_weather(self):
        """Get weather (requires API key)"""
        # You'll need to sign up for a free API key at openweathermap.org
        # Replace 'YOUR_API_KEY' with your actual key
        api_key = "YOUR_API_KEY"
        city = "YourCity"

        if api_key != "YOUR_API_KEY":
            try:
                url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
                response = requests.get(url)
                data = response.json()
                temp = data['main']['temp']
                condition = data['weather'][0]['description']
                self.speak(
                    f"The temperature is {temp} degrees Celsius with {condition}")
            except:
                self.speak("Weather service unavailable")
        else:
            self.speak("Weather feature needs API key setup")
