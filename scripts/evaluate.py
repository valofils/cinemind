"""
scripts/evaluate.py
Offline evaluation of the retrieval pipeline.

Tests a set of golden queries and checks whether the expected title
appears in the top-5 retrieved results.

Run with:  python scripts/evaluate.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
load_dotenv()

from rag.retriever import Retriever

GOLDEN = [
    # (query, expected title substring)
    ("slow melancholic sci-fi about memory and identity", "Blade Runner"),
    ("Korean class divide thriller dark comedy", "Parasite"),
    ("Japanese animated fantasy spirit world", "Spirited Away"),
    ("jazz music obsession drummer conservatory", "Whiplash"),
    ("AI operating system lonely writer romance", "Her"),
    ("lighthouse two men going mad isolation", "Lighthouse"),
    ("Swedish folk horror festival grief", "Midsommar"),
    ("Baltimore drug trade police crime", "Wire"),
    ("1930s Los Angeles noir private detective", "Chinatown"),
    ("Taiwanese family drama generations quiet", "Yi Yi"),
]


def evaluate():
    retriever = Retriever()
    hits = 0
    print(f"\n{'─'*60}")
    print(f"{'QUERY':<45} {'HIT?':>5}  TOP RESULT")
    print(f"{'─'*60}")

    for query, expected in GOLDEN:
        results = retriever.retrieve(query, top_k=5)
        hit = any(expected.lower() in r["title"].lower() for r in results)
        top = results[0]["title"] if results else "—"
        marker = "✓" if hit else "✗"
        print(f"{query[:44]:<45} {marker:>5}  {top}")
        if hit:
            hits += 1

    recall = hits / len(GOLDEN)
    print(f"{'─'*60}")
    print(f"Recall@5: {hits}/{len(GOLDEN)} = {recall:.0%}\n")
    return recall


if __name__ == "__main__":
    evaluate()
