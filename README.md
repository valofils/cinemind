# 🎬 CineMind — AI Film & TV Recommendation Assistant

A production-style **RAG (Retrieval-Augmented Generation)** application built as a capstone project for the [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) curriculum.

Ask CineMind anything about films or shows — it retrieves the most relevant titles from a curated knowledge base using TF-IDF vector search, then generates a personalised recommendation via the Groq LLM API (Llama 3).

---

## Architecture

```
User Query
    │
    ▼
TF-IDF Retriever          ← scikit-learn, 52-title knowledge base
    │  top-5 docs
    ▼
Prompt Assembly           ← system prompt + retrieved context + query
    │
    ▼
Groq LLM (Llama 3)        ← grounded, context-only response
    │
    ▼
Flask API  →  Browser UI
```

| Module (LLM Zoomcamp) | Implementation |
|---|---|
| 1 — Intro / RAG basics | `rag/pipeline.py` — retrieval + prompt assembly |
| 2 — Vector Search | `rag/retriever.py` — TF-IDF with cosine similarity |
| 3 — Agents | Groq chat completions with multi-turn history |
| 4 — Evaluation | `scripts/evaluate.py` — Recall@5 on golden queries |
| 5 — Monitoring | Session stats (query count, avg score) in UI |
| 6 — Best practices | Bigram TF-IDF, mood-augmented query expansion |
| 7 — End-to-End Project | Full Flask app + browser UI |

---

## Requirements

- Python 3.10 or higher
- A free [Groq API key](https://console.groq.com/) (no credit card needed)
- Git (for GitHub upload)

---

## Setup (Windows 11 + VS Code)

### 1. Clone or create the project folder

```powershell
cd C:\Users\YourName\Projects
# If you already have the folder, skip this
git clone https://github.com/YOUR_USERNAME/cinemind.git
cd cinemind
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\activate
```

You should see `(.venv)` in your terminal prompt.

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure your API key

```powershell
copy .env.example .env
```

Open `.env` in VS Code and set your Groq key:

```
GROQ_API_KEY=gsk_your_actual_key_here
GROQ_MODEL=llama3-8b-8192
FLASK_PORT=5000
```

### 5. Run the app

```powershell
python run.py
```

Open your browser at **http://localhost:5000**

---

## Run the Evaluation Script

```powershell
python scripts/evaluate.py
```

This runs 10 golden queries through the retriever and reports **Recall@5**.

---

## Project Structure

```
cinemind/
├── data/
│   └── knowledge_base.json     # 52 curated films and TV shows
├── rag/
│   ├── __init__.py
│   ├── retriever.py            # TF-IDF retrieval engine
│   └── pipeline.py             # RAG pipeline + Groq call
├── app/
│   ├── __init__.py
│   ├── server.py               # Flask API
│   └── static/
│       └── index.html          # Browser UI
├── scripts/
│   └── evaluate.py             # Offline evaluation (Recall@5)
├── .vscode/
│   └── launch.json             # VS Code debug config
├── .env.example
├── .gitignore
├── requirements.txt
└── run.py                      # Entry point
```

---

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET`  | `/` | Serves the UI |
| `POST` | `/api/chat` | `{ query, mood?, session_id }` → `{ reply, retrieved, history_length }` |
| `POST` | `/api/reset` | `{ session_id }` → clears conversation history |
| `GET`  | `/api/kb` | Lists all titles in the knowledge base |

---

## Upload to GitHub

### First time

```powershell
git init
git add .
git commit -m "Initial commit: CineMind RAG app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/cinemind.git
git push -u origin main
```

### Subsequent updates

```powershell
git add .
git commit -m "Your message here"
git push
```

> Make sure `.env` is in `.gitignore` — never commit your API key.

---

## Extending the Project

- **Swap the retriever**: replace TF-IDF with PGVector or Qdrant for semantic (embedding-based) search — this is Module 2 of LLM Zoomcamp.
- **Add evaluation with LLM-as-a-Judge**: have Groq score its own answers — Module 4.
- **Add Grafana monitoring**: log queries and latency to a Postgres database — Module 5.
- **Expand the knowledge base**: add more films to `data/knowledge_base.json` — no code changes needed.

---

## License

MIT
