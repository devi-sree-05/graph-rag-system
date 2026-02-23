import os
from app.ingestion.chunker import chunk_documents
from app.ingestion.entity_extractor import extract_entities_relations
from app.ingestion.graph_builder import GraphBuilder
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

DATA_PATH = "data/documents"

graph = GraphBuilder(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)

for filename in os.listdir(DATA_PATH):
    if filename.endswith(".txt"):
        with open(os.path.join(DATA_PATH, filename), "r", encoding="utf-8") as f:
            text = f.read()

        chunks = chunk_documents(text)

        for chunk in chunks:
            entities, relations = extract_entities_relations(chunk)

            # Insert entities
            for name, label in entities:
                graph.create_entity(name, label)

            # Insert relationships
            for subj, rel, obj in relations:
                graph.create_relation(subj, rel, obj)

graph.close()

print("Ingestion completed.")