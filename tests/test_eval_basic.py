# tests/test_eval_basic.py
import time

from hybrid_search.pipeline import answer_query

def test_retrieval_john_smith():
    """
    EVAL GOAL: Retrieval Quality.
    Given a query about 'John Smith', we expect the retrieved text
    to mention 'John Smith'.
    """
    query = "Who is John Smith?"
    results = answer_query(query)

    assert len(results) > 0, "No results returned for a simple known query."

    # Combine all returned text to search for the answer
    combined_text = " ".join(r["text"] for r in results)
    assert "John Smith" in combined_text, "Retrieved context does not mention 'John Smith'."


def test_retrieval_headquarters():
    """
    EVAL GOAL: Retrieval Quality (second case).
    Query about Acme HQ should retrieve the sentence about Seattle.
    """
    query = "Where is Acme Corp headquartered?"
    results = answer_query(query)

    assert len(results) > 0, "No results returned for Acme HQ query."

    combined_text = " ".join(r["text"] for r in results).lower()
    assert "seattle" in combined_text, "Expected 'Seattle' in retrieved context."


def test_latency_under_two_seconds():
    """
    EVAL GOAL: Latency.
    The whole pipeline for a simple query should finish under 2 seconds.
    (You can tighten this later.)
    """
    start = time.time()
    _ = answer_query("Test latency query")
    duration = time.time() - start

    assert duration < 2.0, f"Query took too long: {duration:.3f}s"
