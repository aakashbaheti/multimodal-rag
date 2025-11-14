# extraction/entity_extractor.py
import re


def extract_entities_and_relationships(text: str):
    """
    Very simple offline entity & relationship extractor for testing.

    - Treat sequences of Capitalized Words as entity names
    - Guess type: if it contains 'Corp', 'Inc', 'Ltd' -> Organization, else Person
    - Create 'related_to' relationships between consecutive entities

    This is obviously not production-level IE, but it's:
    - deterministic
    - testable
    - doesn't call any external API
    """

    # Find sequences of capitalized words (e.g., "John Smith", "Acme Corp")
    candidates = re.findall(r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)", text)

    entities = []
    seen_ids = set()

    for name in candidates:
        cid = name.lower().replace(" ", "_")
        if cid in seen_ids:
            continue

        words = name.split()
        if any(w in ("Corp", "Inc", "Ltd") for w in words):
            etype = "Organization"
            eid = f"org:{cid}"
        else:
            etype = "Person"
            eid = f"person:{cid}"

        entity = {
            "id": eid,
            "name": name,
            "type": etype,
        }
        entities.append(entity)
        seen_ids.add(cid)

    relationships = []
    # Naive: connect each entity to the next as "related_to"
    for i in range(len(entities) - 1):
        relationships.append(
            {
                "source": entities[i]["id"],
                "target": entities[i + 1]["id"],
                "type": "related_to",
            }
        )

    return {
        "entities": entities,
        "relationships": relationships,
    }
