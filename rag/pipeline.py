"""
rag/pipeline.py
Assembles context from retrieved docs and calls the Groq LLM.
"""
import os
from groq import Groq
from .retriever import get_retriever

SYSTEM_PROMPT = """You are CineMind, a knowledgeable and opinionated film and TV guide \
with a cinephile's sensibility. You speak warmly but with conviction.

Rules:
- Only recommend titles that appear in the CONTEXT block below. Never invent titles.
- Reference 2–4 titles per response, maximum.
- Always quote the title exactly as it appears in the context.
- Be specific about why each pick suits the user's mood or request.
- Keep responses under 280 words.
- Format: plain prose, no bullet points or markdown headers."""


def build_context(retrieved: list[dict]) -> str:
    blocks = []
    for item in retrieved:
        block = (
            f"Title: {item['title']} ({item['year']})\n"
            f"Genre: {', '.join(item['genre'])}\n"
            f"Mood: {', '.join(item['mood'])}\n"
            f"Director: {item['director']}\n"
            f"Description: {item['desc']}"
        )
        blocks.append(block)
    return "\n\n---\n\n".join(blocks)


def ask(query: str, history: list[dict], mood: str | None = None) -> tuple[str, list[dict]]:
    """
    Run the full RAG pipeline.

    Returns:
        reply (str): LLM response
        retrieved (list[dict]): documents used as context
    """
    retriever = get_retriever()
    full_query = f"{query} mood:{mood}" if mood else query
    retrieved = retriever.retrieve(full_query, top_k=5)

    context = build_context(retrieved)
    user_message = (
        f"User request: {query}"
        + (f"\nUser mood filter: {mood}" if mood else "")
        + f"\n\nCONTEXT (use only these titles):\n{context}"
    )

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    # Include prior turns (cap at last 8 to stay within context limits)
    messages += history[-8:]
    messages.append({"role": "user", "content": user_message})

    client = Groq(api_key=os.environ["GROQ_API_KEY"])
    completion = client.chat.completions.create(
        model=os.environ.get("GROQ_MODEL", "llama3-8b-8192"),
        messages=messages,
        max_tokens=512,
        temperature=0.75,
    )

    reply = completion.choices[0].message.content
    return reply, retrieved
