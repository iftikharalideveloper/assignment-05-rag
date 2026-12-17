import json
from pathlib import Path

from load import load
from chunk import chunk

documents = load("docs")

records = []

for doc in documents:
    chunks = chunk(doc["text"])

    for i, piece in enumerate(chunks):
        record = {"id": f"{doc['source']}#{i}", "source": doc["source"], "text": piece}

        records.append(record)

# Save records to JSON
Path("index").mkdir(exist_ok=True)

with open("index/records.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

print(f"Saved {len(records)} chunk records.")

# Display records
for record in records:
    print(record)
