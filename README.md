# AgriBot – AI Chatbot for IoT-Based Smart Farm Monitoring and Irrigation

UNAI TECH Virtual Internship Program 2026 | Domain: AI & Automation
Author: Bavadharani G

AgriBot lets a farmer check field conditions, receive low-moisture alerts and control a water pump
by chatting with a Telegram bot. Sensor data flows through MQTT into MySQL, where it is analysed
and shown on a dashboard.

## Status
- [x] Planning documents (ideation, blueprint, development plan)
- [x] Development environment and repository set up
- [ ] Sensor simulator and MQTT pipeline
- [ ] Telegram chatbot
- [ ] Alerts, Auto mode and dashboard
- [ ] ESP32 hardware integration (optional)

## Project structure
```
agribot/
├── docs/             project documents (blueprint, plan, diagrams)
├── src/
│   ├── simulator/    sensor data simulator (publishes to MQTT)
│   ├── backend/      MQTT subscriber, database logic, alert rules
│   └── bot/          Telegram chatbot
├── database/         MySQL schema (schema.sql)
├── dashboard/        Power BI file and exports
├── hardware/esp32/   ESP32 code (later phase)
├── tests/            test scripts
├── verify_setup.py   checks that the environment is ready
├── requirements.txt  Python libraries
└── .env.example      template for secrets (copy to .env)
```

## Setup
1. Install Python 3, Git, MySQL and Mosquitto.
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install libraries: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in your own values (never commit `.env`).
5. Check the environment: `python verify_setup.py`

## Security
Passwords, the Telegram bot token and other secrets are stored only in `.env`,
which is listed in `.gitignore` and is never uploaded to GitHub.
## Day 2 update
Practised Git and GitHub: configuration, commits and push.