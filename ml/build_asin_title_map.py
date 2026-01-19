import gzip
import json

meta_file = "data/raw/meta_Electronics.json.gz"
output_file = "data/processed/asin_to_title.json"

print("Building ASIN → Title map...")

asin_title = {}
scanned = 0

with gzip.open(meta_file, "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        scanned += 1

        asin = data.get("asin")
        title = data.get("title")

        if asin and title:
            asin_title[asin] = title

        if scanned % 500_000 == 0:
            print(f"Scanned {scanned:,} records...")

print("\nScan complete.")
print("Total metadata records scanned:", scanned)
print("Total ASINs mapped:", len(asin_title))

with open(output_file, "w") as f:
    json.dump(asin_title, f)

print("\nSaved ASIN → Title map to:", output_file)