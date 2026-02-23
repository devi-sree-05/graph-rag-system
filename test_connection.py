from neo4j import GraphDatabase

uri = "bolt://127.0.0.1:7687"
user = "neo4j"
password = "graphragtest@123"

driver = GraphDatabase.driver(uri, auth=(user, password))

with driver.session() as session:
    result = session.run("RETURN 'Neo4j Connected Successfully' AS message")
    print(result.single()["message"])

driver.close()