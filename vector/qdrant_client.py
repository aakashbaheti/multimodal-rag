# vector/qdrant_client.py
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from .embed import get_embedding

# In-memory Qdrant client (no Docker needed)
client = QdrantClient(":memory:")

def init_collection(name="docs"):
    # Use a sample embedding to get the vector size
    sample_emb = get_embedding("test")
    client.recreate_collection(
        collection_name=name,
        vectors_config=VectorParams(size=len(sample_emb), distance=Distance.COSINE)
    )

def add_documents(docs, collection="docs"):
    """
    docs: list of dicts like:
    {
      "text": "...",
      "metadata": { ... }
    }
    """
    points = []
    for i, doc in enumerate(docs):
        emb = get_embedding(doc["text"])
        # Put BOTH metadata and text into payload
        payload = {**doc.get("metadata", {}), "text": doc["text"]}
        points.append(
            PointStruct(
                id=i,
                vector=emb,
                payload=payload
            )
        )
    client.upsert(collection_name=collection, points=points)

def search(query, collection="docs", limit=5):
    emb = get_embedding(query)
    res = client.search(collection_name=collection, query_vector=emb, limit=limit)
    return res
