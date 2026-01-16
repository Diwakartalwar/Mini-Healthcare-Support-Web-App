from flask import Flask, render_template,Request, request
import sqlite3
import os
from openai import OpenAI
from flask import jsonify

app = Flask(__name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = None
if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)


SYSTEM_PROMPT = """
You are CareBot, a healthcare support assistant for an NGO.

Rules you must follow:
- Provide only general health information
- Do NOT diagnose medical conditions
- Do NOT prescribe medications
- Be calm, supportive, and respectful
- Always include a disclaimer
- If the issue sounds serious, advise consulting a qualified medical professional
- Keep responses concise (max 150 words)
-keep the responses professional yet friendly
- dont use complex medical jargon
- Always end with: "Remember, I'm here to help, but it's important to seek advice from a healthcare professional for any serious concerns."

Tone: friendly, simple, non-judgmental
"""


def ai_analyze(description):
    priority = "Low"

    if any(word in description.lower() for word in ["pain", "urgent", "severe", "high", "persistent", "worsening", "sudden","fever","infection","injury","allergic reaction","bleeding"]):
        priority = "Medium"

    if any(word in description.lower() for word in ["emergency", "depression", "suicide","severe","bleeding","unconscious","chest pain","difficulty breathing","stroke","severe injury","severe allergic reaction","overdose","severe burns","severe abdominal pain","sudden weakness","confusion","high fever"]):
        priority = "High"

    summary = description[:120] + "..." if len(description) > 120 else description
    return summary, priority

def save_to_db(name, age, issue, description, email, priority):
    conn = sqlite3.connect("requests.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            issue TEXT,
            description TEXT,
            email TEXT,
            priority TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO requests (name, age, issue, description, email, priority)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, issue, description, email, priority))

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    age = request.form["age"]
    issue = request.form["issue"]
    description = request.form["description"]
    email = request.form["email"]

    summary, priority = ai_analyze(description)
    save_to_db(name, age, issue, description, email, priority)
    return render_template(
        "success.html",
        name=name,
        age=age,
        email=email,
        issue=issue,
        summary=summary,
        priority=priority
    )

@app.route("/admin")
def admin():
    conn = sqlite3.connect("requests.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM requests")
    data = cursor.fetchall()
    conn.close()
    return {"data": data}



@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            max_tokens=150
        )

        reply = response.choices[0].message.content
    except Exception:
        # Fallback response if API quota is exceeded
        reply = (
            "I’m CareBot 🤖. I can provide general health information only.\n\n"
            "For serious symptoms or emergencies, please consult a qualified "
            "medical professional immediately.\n\n"
            "(Note: AI service temporarily unavailable)"
        )

    return jsonify({"reply": reply})

import qrcode
import os

@app.route("/qr")
def generate_qr():
    # URL that the QR should open
    app_url = "http://127.0.0.1:5000/"

    # Ensure static folder exists
    if not os.path.exists("static"):
        os.makedirs("static")

    qr_path = "static/healthcare_qr.png"

    qr = qrcode.make(app_url)
    qr.save(qr_path)

    return render_template("qr.html", qr_image=qr_path)


if __name__ == "__main__":
    app.run(debug=True)

