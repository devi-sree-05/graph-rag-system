def get_related_subgraph(driver, entity_name):
    with driver.session() as session:
        result = session.run(
            """
            MATCH (a)-[r]->(b)
            WHERE a.name = $entity
            RETURN a.name, type(r), b.name
            """,
            entity=entity_name
        )
        return result.data()