📖 Overview:
This is a Telegram Bot built using the python-telegram-bot library.
The project includes a demo department list manager to showcase how user input can be stored and managed with bot states.

Bot Workflow (Applications):
🤖 Robot Control Application
The bot acts as a remote controller for a robot using Telegram chat:
1.	User sends a movement command like forward, backward, left, right, or stop.
2.	Bot processes the command and sends confirmation (e.g., “🤖 Robot moving forward”).
3.	In real hardware integration:
o	The bot forwards commands to a microcontroller (Arduino, ESP32, Raspberry Pi).
o	Communication can be done via Bluetooth (HC-05), WiFi (ESP8266/ESP32 + MQTT/HTTP), or Serial (USB).
o	The robot executes the movement physically.
📌 Application Example:
•	A quadruped robot moves forward when user types forward.
•	A wheeled robot turns left when user types left.
•	A surveillance robot stops when user types stop.

🏠 Smart Home Appliance Control Application:
The bot can control home devices like lights, fans, and TV directly from Telegram:
1.	User sends appliance commands like light on, fan off, or tv on.
2.	Bot identifies the device and replies with confirmation (e.g., “✅ Light turned ON”).
3.	In real hardware integration:
o	Bot triggers GPIO pins of Raspberry Pi connected to relays.
o	Or sends commands to an ESP8266/ESP32 that controls appliances.
o	Can also call APIs of smart home platforms (e.g., Home Assistant, Blynk).
4.	The appliance physically switches ON/OFF.
📌 Application Example:
•	User types light off → The living room light turns OFF.
•	User types fan on → The ceiling fan starts running.
•	User types tv off → The television turns OFF.

⚙️ Technical Details:
•	Language: Python 3.9+
•	Library: python-telegram-bot v20+
•	Bot Workflow:
1.	User sends command in Telegram.
2.	This bot responds to user commands and performs the corresponding action.
   
▶️ Setup & Run
1️⃣ Install Python Libraries
pip install python-telegram-bot==20.3
2️⃣ Create a Telegram Bot
•	Open Telegram → Search BotFather
•	Run /start → /newbot
•	Get your API Token
3️⃣ Add Token in Code
Edit your script and replace with your bot token:
app = Application.builder().token("YOUR_BOT_TOKEN").build()
4️⃣ Run the Program
python bot.py
5️⃣ Use the Bot in Telegram
Examples:
start
add
list 
remove
