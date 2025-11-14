# tests/conftest.py
import os
import sys
import pytest

# --- Make sure the project root is on sys.path ---
# tests/ is inside the project folder, so go one level up
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Now these imports should work
from vector.qdrant_client import init_collection, add_documents


@pytest.fixture(scope="session", autouse=True)
def setup_vector_store():
    """
    This fixture runs once per test session, initializes the collection,
    and adds a tiny test corpus that all tests can query.
    """
    init_collection()

    docs = [
        {
            "text": "John Smith is a software engineer at Acme Corp.",
            "metadata": {
                "source": "unit_test_doc",
                "modality": "text",
            },
        },
        {
            "text": "Acme Corp is headquartered in Seattle.",
            "metadata": {
                "source": "unit_test_doc",
                "modality": "text",
            },
        },
    ]

    add_documents(docs)

    yield
