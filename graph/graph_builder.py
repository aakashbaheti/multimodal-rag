import os
import pickle
import networkx as nx

class KnowledgeGraph:
    def __init__(self):
        self.G = nx.MultiDiGraph()

    def add_extraction(self, extraction, metadata=None):
        metadata = metadata or {}
        for ent in extraction.get("entities", []):
            self.G.add_node(ent["id"], **ent, **metadata)
        for rel in extraction.get("relationships", []):
            self.G.add_edge(
                rel["source"],
                rel["target"],
                type=rel["type"],
                **metadata
            )

    def save(self, path="graph/knowledge_graph.gpickle"):
        # ✅ make sure the directory exists
        os.makedirs(os.path.dirname(path), exist_ok=True)

        # ✅ save using pickle (robust across NetworkX versions)
        with open(path, "wb") as f:
            pickle.dump(self.G, f)

    def load(self, path="graph/knowledge_graph.gpickle"):
        with open(path, "rb") as f:
            self.G = pickle.load(f)
