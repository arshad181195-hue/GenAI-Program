import json
import os
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

# -----------------------------
# Load Schemes
# -----------------------------

with open("data/tn_schemes.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)

results = []

# -----------------------------
# Extract Entities
# -----------------------------

for i, scheme in enumerate(schemes, start=1):

    print(f"Processing {i}/{len(schemes)}")

    prompt = f"""
You are an expert in extracting structured information from Tamil Nadu Government schemes.

Extract the following information.

Return ONLY valid JSON.

Fields:

{{
"scheme":"",
"department":"",
"beneficiaries":[],
"benefits":[],
"eligibility":[],
"documents":[],
"application_offices":[],
"keywords":[]
}}

Scheme Name:
{scheme['scheme_name']}

Scheme Details:
{scheme['content']}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    data = json.loads(
        response.choices[0].message.content
    )

    results.append(data)

# -----------------------------
# Save
# -----------------------------

with open("kg_entities.json", "w", encoding="utf-8") as f:

    json.dump(
        results,
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nDone!")
print(f"Extracted {len(results)} schemes.")