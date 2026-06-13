"""
app/server.py
Flask backend — serves the HTML frontend and exposes the RAG API.
"""
import os
from pathlib import Path
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

from rag import ask

BASE_DIR = Path(__file__).parent.parent
STATIC_DIR = BASE_DIR / "app" / "static"

app = Flask(__name__, static_folder=str(STATIC_DIR))
CORS(app)

# In-memory session store (single-user dev server)
_sessions: dict[str, list[dict]] = {}


@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    session_id = data.get("session_id", "default")
    query = data.get("query", "").strip()
    mood = data.get("mood") or None

    if not query:
        return jsonify({"error": "query is required"}), 400

    history = _sessions.get(session_id, [])

    try:
        reply, retrieved = ask(query, history, mood)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    # Update history with the raw user query (not the RAG-augmented one)
    history.append({"role": "user", "content": query})
    history.append({"role": "assistant", "content": reply})
    _sessions[session_id] = history

    return jsonify({
        "reply": reply,
        "retrieved": [
            {
                "title": r["title"],
                "year": r["year"],
                "genre": r["genre"],
                "mood": r["mood"],
                "director": r["director"],
                "score": round(r["score"], 4),
            }
            for r in retrieved
        ],
        "history_length": len(history),
    })


@app.route("/api/reset", methods=["POST"])
def reset():
    data = request.get_json(force=True)
    session_id = data.get("session_id", "default")
    _sessions.pop(session_id, None)
    return jsonify({"status": "ok"})


@app.route("/api/kb", methods=["GET"])
def knowledge_base():
    import json
    kb_path = BASE_DIR / "data" / "knowledge_base.json"
    with open(kb_path, "r", encoding="utf-8") as f:
        kb = json.load(f)
    return jsonify({"count": len(kb), "titles": [i["title"] for i in kb]})


if __name__ == "__main__":
    port = int(os.environ.get("FLASK_PORT", 5000))
    print(f"\n  CineMind running → http://localhost:{port}\n")
    app.run(debug=True, port=port)
