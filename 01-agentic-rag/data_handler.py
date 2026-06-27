import requests
import json


docs_url = "https://datatalks.club/faq/json/courses.json"
response = requests.get(docs_url, timeout=30)
response.raise_for_status()
courses = response.json()

with open("dataset/courses.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, ensure_ascii=False, indent=2)
