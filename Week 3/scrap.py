import requests

url = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

response = requests.get(url)

with open("page.html", "w", encoding="utf-8") as file:
    file.write(response.text)

print("HTML saved successfully!")