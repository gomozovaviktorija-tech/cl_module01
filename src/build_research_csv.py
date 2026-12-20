
import csv
import json
import hashlib
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"

with (RAW / "research_sources.csv").open(
    encoding="utf-8", newline=""
) as f:
    sources = list(csv.DictReader(f))

records = []

for source in sources:

    path = ROOT / source["raw_file"]

    assert hashlib.sha256(
        path.read_bytes()
    ).hexdigest() == source["raw_sha256"]

    page = json.loads(
        path.read_bytes()
    )["query"]["pages"][0]

    records.append({
        "record_key": source["record_key"],
        "source_key": "wikipedia_ru",
        "source_name": "Русская Википедия",
        "license": source["license"],
        "genre": "encyclopedia",
        "date": page["revisions"][0]["timestamp"][:10],
        "text": page["extract"]
    })

buffer = io.StringIO(newline="")

writer = csv.DictWriter(
    buffer,
    fieldnames=list(records[0])
)
writer.writeheader()
writer.writerows(records)

rebuilt = buffer.getvalue().encode("utf-8")

output = RAW / "research_from_lr1.csv"

if output.exists():
    assert output.read_bytes() == rebuilt, (
        "Исходный и восстановленный CSV различаются"
    )
else:
    output.write_bytes(rebuilt)

print("Документов:", len(records))
print("SHA-256:", hashlib.sha256(rebuilt).hexdigest())
print("RESEARCH_REBUILD_PASS")
