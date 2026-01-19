import gzip
import json

reviews_file = "data/raw/Electronics_5.json.gz"
asins_file = "data/processed/computers_asins.txt"
output_file = "data/processed/computers_reviews.json"

print("Loading computer ASIN list...")

with open(asins_file, "r") as f:
    computer_asins = set(line.strip() for line in f)

print("Total computer ASINs loaded:", len(computer_asins))

print("\nFiltering reviews dataset...")

kept = 0
scanned = 0

with gzip.open(reviews_file, "rt", encoding="utf-8") as fin, \
     open(output_file, "w") as fout:

    for line in fin:
        scanned += 1
        data = json.loads(line)

        asin = data.get("asin")

        if asin in computer_asins:
            fout.write(json.dumps(data) + "\n")
            kept += 1

        if scanned % 500_000 == 0:
            print(f"Scanned {scanned:,} reviews... | Kept {kept:,}")

print("\nFiltering complete.")
print("Total reviews scanned:", scanned)
print("Total computer reviews kept:", kept)
print("Saved filtered dataset to:", output_file)