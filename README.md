# Mini-Healthcare-Support-Web-App
This is a concept-level healthcare support web application designed for NGOs and community healthcare initiatives.
This is a concept-level healthcare support web application designed for NGOs and community healthcare initiatives.

The app allows patients to submit support requests digitally and enables NGOs to:

Collect requests efficiently

Auto-prioritize cases

Provide general health guidance using an AI-inspired chatbot

Improve accessibility via QR-based access
Features
1. Patient Support Request Form

Collects basic patient information:

Name

Age

Issue category

Description

Contact email

Designed for use in clinics, health camps, or NGO outreach programs

2. Automation / AI Idea
🔹 Auto Summary & Priority Detection

When a request is submitted:

The system generates a short summary

Assigns a priority level (Low / Medium / High) using keyword-based logic

This helps NGO volunteers quickly identify urgent cases.

This is a lightweight, explainable automation approach suitable for early-stage NGO systems.

3. CareBot – Healthcare Support Chatbot (Concept-Level)

Provides general health information only

Designed for FAQs and awareness

Includes strict safety guardrails:

No diagnosis

No prescriptions

Always advises consulting medical professionals for serious issues

AI Integration Notes

The chatbot is designed to work with OpenAI’s API if an API key is configured

If the AI service is unavailable or no API key is provided, the system gracefully falls back to predefined safe responses

This ensures the app runs reliably without requiring paid APIs.

4. Database Storage (SQLite)

All submitted requests are stored locally using SQLite

No external database setup required

Suitable for demos and small NGO deployments

Stored fields include:

Name

Age

Issue type

Description

Email

Priority level

5. Admin View (Read-Only)

A simple admin endpoint allows viewing stored requests in JSON format

Intended for NGO volunteers or coordinators

Admin Access (Demo):

http://127.0.0.1:5000/admin


In a real deployment, this would be protected via authentication.

6. QR Code Access

The app generates a QR code that opens the main form

Useful for:

Clinics

Health camps

Posters or pamphlets

QR Access Page:

http://127.0.0.1:5000/qr


Patients can scan and directly submit requests without assistance.

Tech Stack

Backend: Python, Flask

Frontend: HTML, CSS

Database: SQLite

Automation / AI Concept: Rule-based logic + optional OpenAI API

Other Tools: QR Code generation (qrcode, pillow)

Project Structure
healthcare-support-flask/
│
├── app.py
├── requirements.txt
├── requests.db
├── static/
│   ├── style.css
│   └── healthcare_qr.png
└── templates/
    ├── index.html
    ├── success.html
    ├── chatbot.html
    └── qr.html

How to Run the App
1. Install dependencies
pip install -r requirements.txt

2. Run the Flask app
python app.py

3. Open in browser

Main App:
http://127.0.0.1:5000/

Chatbot:
http://127.0.0.1:5000/chatbot

QR Access:
http://127.0.0.1:5000/qr

(Optional) OpenAI API Key Setup

Not required to run the app

If you want to enable live AI responses:

Windows (PowerShell)
$env:OPENAI_API_KEY="your_api_key_here"