# hybrid_search/topic_rerank.py
from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rerank_by_topic(query: str, results: List[Dict], weight: float = 0.4):
    """
    results: list of dicts like { "score": float, "text": str, "metadata": {...} }

    We:
    - Build TF-IDF vectors for [query] + [doc texts]
    - Compute cosine similarity between query vector and each doc
    - Update score: new_score = (1 - weight) * old_score + weight * topic_sim
    - Return new list sorted by new_score desc
    """
    if not results:
        return results

    texts = [r["text"] for r in results]
    corpus = [query] + texts

    vectorizer = TfidfVectorizer(max_features=1000, stop_words="english")
    tfidf = vectorizer.fit_transform(corpus)
    query_vec = tfidf[0:1]
    doc_vecs = tfidf[1:]

    sims = cosine_similarity(query_vec, doc_vecs)[0]  # shape (n_docs,)

    reranked = []
    for r, sim in zip(results, sims):
        old_score = r.get("score", 0.0)
        new_score = (1 - weight) * old_score + weight * float(sim)
        nr = dict(r)
        nr["topic_score"] = float(sim)
        nr["score"] = new_score
        reranked.append(nr)

    reranked.sort(key=lambda x: x["score"], reverse=True)
    return reranked
