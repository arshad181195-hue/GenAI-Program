import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

from entity_extractor import extract_entities

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

# --------------------------------------------------
# Neo4j Driver
# --------------------------------------------------

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    )
)

# --------------------------------------------------
# Graph Search
# --------------------------------------------------

def graph_search(question):
    """
    Search the Knowledge Graph using entities extracted
    from the user's question.

    Returns:
        list[str]
    """

    entities = extract_entities(question)

    if not entities:
        return []

    query = """
    MATCH (s:Scheme)-[:HAS_KEYWORD]->(k:Keyword)
    WHERE toLower(k.name) CONTAINS toLower($keyword)
    RETURN DISTINCT s.name AS scheme
    ORDER BY scheme
    """

    schemes = set()

    with driver.session() as session:

        for entity in entities:

            result = session.run(
                query,
                keyword=entity
            )

            for row in result:

                if row["scheme"]:
                    schemes.add(row["scheme"])

    return sorted(list(schemes))


# --------------------------------------------------
# CLI Test
# --------------------------------------------------

if __name__ == "__main__":

    print("=" * 60)
    print("Knowledge Graph Search")
    print("=" * 60)

    while True:

        question = input("\nQuestion: ")

        if question.lower() == "exit":
            break

        entities = extract_entities(question)

        print("\nEntities Found:")
        print(entities)

        results = graph_search(question)

        print("\nSchemes Found:\n")

        if not results:

            print("No schemes found.")

        else:

            for scheme in results:

                print("-", scheme)
