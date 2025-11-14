def classify_query(query: str):
    # super simple classifier
    if "summarize" in query.lower():
        return "summarization"
    elif "relationship" in query.lower() or "how are" in query.lower():
        return "semantic_linkage"
    else:
        return "lookup"
