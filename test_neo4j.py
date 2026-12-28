import os
import certifi
import ssl
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

ssl_context = ssl.create_default_context(cafile=certifi.where())

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    ),
    ssl_context=ssl_context
)

with driver.session() as session:
    result = session.run("RETURN 'Connected Successfully' AS message")

    print(result.single()["message"])

driver.close()