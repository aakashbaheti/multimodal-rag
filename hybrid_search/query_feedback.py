# hybrid_search/query_feedback.py
import re

def get_query_feedback(query: str):
    """
    Return a list of suggestions to improve a query.
    """
    q = query.strip()
    suggestions = []

    if len(q) < 5:
        suggestions.append("Try adding more detail (at least a few words).")

    if len(q.split()) < 3:
        suggestions.append("Add specific entities or keywords, like a person or organization name.")

    if not re.search(r"\b(who|what|when|where|why|how)\b", q.lower()):
        suggestions.append("Consider phrasing your query as a question, e.g., 'What is ...?'")

    # Check for super generic terms
    generic_terms = ["thing", "stuff", "this", "that"]
    if any(t in q.lower().split() for t in generic_terms):
        suggestions.append("Replace generic words like 'thing' or 'stuff' with more specific terms.")

    return suggestions
