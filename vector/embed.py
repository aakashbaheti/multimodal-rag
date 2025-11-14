# vector/embed.py
import hashlib
import math

# Dimension of our fake embeddings
EMBED_DIM = 128


def _hash_to_floats(text: str, dim: int = EMBED_DIM):
    """
    Deterministic 'embedding' for a piece of text, purely offline.

    We:
    - Hash the text with SHA256
    - Stretch the bytes to the needed length
    - Convert chunks to floats in [0, 1)
    - L2-normalize the vector

    This is NOT semantically meaningful, but it's perfect for tests:
    same text -> same vector, different text -> different vector.
    """
    if not text:
        text = " "  # avoid empty string edge case

    # SHA256 gives 32 bytes
    h = hashlib.sha256(text.encode("utf-8")).digest()

    # We need dim * 4 bytes (since we'll convert each 4 bytes to one float)
    needed = dim * 4
    buf = (h * ((needed // len(h)) + 1))[:needed]

    vals = []
    for i in range(0, needed, 4):
        chunk = buf[i:i+4]
        # Convert 4 bytes to an int
        v = int.from_bytes(chunk, "little", signed=False)
        # Map to [0, 1)
        vals.append(v / (2**32))

    # L2 normalize
    norm = math.sqrt(sum(v * v for v in vals))
    if norm == 0:
        return vals
    return [v / norm for v in vals]


def get_embedding(text: str):
    return _hash_to_floats(text, EMBED_DIM)
