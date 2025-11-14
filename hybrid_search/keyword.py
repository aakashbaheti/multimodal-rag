def keyword_filter(docs, query: str):
    q_words = set(query.lower().split())
    scored = []
    for d in docs:
        score = sum(w in d["text"].lower() for w in q_words)
        scored.append((score, d))
    scored.sort(reverse=True, key=lambda x: x[0])
    return [d for s, d in scored if s > 0]
