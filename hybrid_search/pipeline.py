# hybrid_search/pipeline.py
import time
import logging

from .triage import classify_query
from vector.qdrant_client import search as vector_search

logger = logging.getLogger(__name__)

def answer_query(query: str):
    """
    Main entry point for answering a user query.
    For now: vector search only, but wrapped so tests and UI use this.
    """
    start = time.time()
    qtype = classify_query(query)

    # Vector search returns Qdrant ScoredPoint objects
    raw_results = vector_search(query)

    # Convert to simple Python dicts
    results = []
    for r in raw_results:
        # r.payload contains {"text": "...", ...}
        results.append({
            "score": r.score,
            "text": r.payload.get("text", ""),
            "metadata": {k: v for k, v in r.payload.items() if k != "text"}
        })

    duration = time.time() - start
    logger.info(
        f"[answer_query] query='{query}' type='{qtype}' "
        f"latency={duration:.3f}s hits={len(results)}"
    )

    return results
