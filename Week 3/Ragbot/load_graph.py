import json
import os

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USERNAME"),
        os.getenv("NEO4J_PASSWORD")
    )
)

with open("kg_entities.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)


def create_graph(tx, scheme):

    # -----------------------------
    # Scheme
    # -----------------------------

    tx.run("""
    MERGE (s:Scheme {name:$scheme})
    """,
    scheme=scheme["scheme"]
    )

    # -----------------------------
    # Department
    # -----------------------------

    if scheme["department"]:

        tx.run("""
        MERGE (d:Department {name:$department})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:BELONGS_TO]->(d)
        """,
        scheme=scheme["scheme"],
        department=scheme["department"]
        )

    # -----------------------------
    # Beneficiaries
    # -----------------------------

    for b in scheme["beneficiaries"]:

        tx.run("""
        MERGE (n:Beneficiary {name:$beneficiary})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:FOR]->(n)
        """,
        scheme=scheme["scheme"],
        beneficiary=b
        )

    # -----------------------------
    # Benefits
    # -----------------------------

    for benefit in scheme["benefits"]:

        tx.run("""
        MERGE (n:Benefit {name:$benefit})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:HAS_BENEFIT]->(n)
        """,
        scheme=scheme["scheme"],
        benefit=benefit
        )

    # -----------------------------
    # Eligibility
    # -----------------------------

    for e in scheme["eligibility"]:

        tx.run("""
        MERGE (n:Eligibility {name:$eligibility})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:HAS_ELIGIBILITY]->(n)
        """,
        scheme=scheme["scheme"],
        eligibility=e
        )

    # -----------------------------
    # Documents
    # -----------------------------

    for d in scheme["documents"]:

        tx.run("""
        MERGE (n:Document {name:$document})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:REQUIRES]->(n)
        """,
        scheme=scheme["scheme"],
        document=d
        )

    # -----------------------------
    # Application Office
    # -----------------------------

    for office in scheme["application_offices"]:

        tx.run("""
        MERGE (n:ApplicationOffice {name:$office})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:APPLY_AT]->(n)
        """,
        scheme=scheme["scheme"],
        office=office
        )

    # -----------------------------
    # Keywords
    # -----------------------------

    for keyword in scheme["keywords"]:

        tx.run("""
        MERGE (n:Keyword {name:$keyword})

        MERGE (s:Scheme {name:$scheme})

        MERGE (s)-[:HAS_KEYWORD]->(n)
        """,
        scheme=scheme["scheme"],
        keyword=keyword
        )


with driver.session() as session:

    for scheme in schemes:

        session.execute_write(create_graph, scheme)

driver.close()

print("=" * 50)
print("Knowledge Graph Loaded Successfully")
print("=" * 50)
print(f"Schemes Loaded : {len(schemes)}")
print(f"Loading: {scheme['scheme']}", flush=True)