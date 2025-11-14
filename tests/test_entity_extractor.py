from extraction.entity_extractor import extract_entities_and_relationships

def test_offline_extractor_basic():
    text = "John Smith works at Acme Corp in Seattle."
    result = extract_entities_and_relationships(text)

    assert len(result["entities"]) > 0
