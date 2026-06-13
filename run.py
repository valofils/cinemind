"""
run.py — entry point for CineMind.
Run with:  python run.py
"""
from app.server import app
import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    port = int(os.environ.get("FLASK_PORT", 5000))
    print(f"\n  CineMind → http://localhost:{port}\n")
    app.run(debug=True, port=port)
