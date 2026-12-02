# Vivasayi AI – Smart Agriculture Assistant

## Files
- `app.py` – Flask backend and Gemini AI connection
- `templates/index.html` – responsive Tamil/English chatbot website
- `requirements.txt` – Python dependencies
- `.env.example` – environment variable template

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create a virtual environment and install requirements:
   `python -m venv venv`
   Windows: `venv\Scripts\activate`
   `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own Gemini API key.
5. Run: `python app.py`
6. Open `http://127.0.0.1:5000`

Keep `.env` private. Never upload your API key to GitHub or share it in screenshots.
This is a student prototype. AI agriculture guidance is preliminary and should be verified
with a local agriculture officer/KVK before taking action.
