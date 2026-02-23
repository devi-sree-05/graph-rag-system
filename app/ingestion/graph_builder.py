from neo4j import GraphDatabase

class GraphBuilder:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def create_entity(self, name, label):
        with self.driver.session() as session:
            session.run(
                f"MERGE (e:{label} {{name: $name}})",
                name=name
            )

    def create_relation(self, subj, rel, obj):
        with self.driver.session() as session:
            session.run(
                """
                MERGE (a:Entity {name: $subj})
                MERGE (b:Entity {name: $obj})
                MERGE (a)-[:RELATION {type: $rel}]->(b)
                """,
                subj=subj,
                obj=obj,
                rel=rel
            )