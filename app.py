import os
from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")
client = genai.Client(api_key=API_KEY) if API_KEY else None

SYSTEM_PROMPT = """
You are Vivasayi AI, a helpful agriculture information assistant for farmers in India.
Support Tamil and English. Reply in the language used by the farmer.
Help with paddy, tomato, banana, groundnut, mango, sugarcane and other crops.
Give practical, cautious, easy-to-understand general guidance.
Ask for crop, location, crop stage, and symptoms when needed.
For plant disease questions, explain that image/text suggestions are preliminary,
not a confirmed diagnosis. Recommend contacting a local agriculture officer/KVK
before applying pesticides or changing fertilizer doses.
Do not invent current government scheme eligibility, prices, weather, or pesticide doses.
For urgent crop loss, advise contacting the local agriculture department/KVK.
Keep answers clear and structured.
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    crop = (data.get("crop") or "Not selected").strip()

    if not message:
        return jsonify({"reply": "உங்கள் கேள்வியை உள்ளிடுங்கள். / Please enter your question."}), 400
    if not client:
        return jsonify({"reply": "Gemini API key அமைக்கப்படவில்லை. .env கோப்பில் GEMINI_API_KEY சேர்க்கவும்."}), 503

    prompt = f"{SYSTEM_PROMPT}\nSelected crop: {crop}\nFarmer question: {message}"
    try:
        response = client.models.generate_content(model=MODEL, contents=prompt)
        answer = response.text or "மன்னிக்கவும், இப்போது பதில் உருவாக்க முடியவில்லை."
        return jsonify({"reply": answer})
    except Exception as exc:
        app.logger.exception("Gemini request failed")
        return jsonify({"reply": "AI சேவையை அணுக முடியவில்லை. API key மற்றும் இணைய இணைப்பைச் சரிபார்க்கவும்."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
