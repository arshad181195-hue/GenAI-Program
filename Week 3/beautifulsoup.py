import json
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://www.tn.gov.in/"
SCHEME_LIST_URL = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

headers = {
    "User-Agent": "Mozilla/5.0"
}

# -----------------------------
# Get Scheme List
# -----------------------------
response = requests.get(SCHEME_LIST_URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

scheme_container = soup.find("ul", id="content")

schemes = scheme_container.find_all("a")

print(f"Found {len(schemes)} schemes\n")

all_scheme_details = []

# -----------------------------
# Visit Every Scheme
# -----------------------------
for i, scheme in enumerate(schemes, start=1):

    scheme_name = scheme.get_text(strip=True)

    scheme_url = urljoin(BASE_URL, scheme["href"])

    print(f"[{i}/{len(schemes)}] {scheme_name}")

    try:

        detail_response = requests.get(
            scheme_url,
            headers=headers,
            timeout=30
        )

        detail_response.raise_for_status()

        detail_soup = BeautifulSoup(
            detail_response.text,
            "html.parser"
        )

        # Get entire visible page text
        page_text = detail_soup.get_text(
            separator="\n",
            strip=True
        )

        scheme_data = {
            "scheme_name": scheme_name,
            "url": scheme_url,
            "page_title": detail_soup.title.text.strip() if detail_soup.title else "",
            "content": page_text
        }

        all_scheme_details.append(scheme_data)

    except Exception as e:

        print(f"Failed : {scheme_name}")
        print(e)

    time.sleep(1)

# -----------------------------
# Save JSON
# -----------------------------
with open(
    "tn_schemes.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        all_scheme_details,
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nCompleted")
print(f"Saved {len(all_scheme_details)} schemes")