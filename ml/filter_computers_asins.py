import gzip
import json

meta_file = "data/raw/meta_Electronics.json.gz"
output_file = "data/processed/computers_asins.txt"

KEYWORDS = [
    "laptop", "notebook", "macbook", "chromebook",
    "pc", "computer", "desktop", "workstation",
    "monitor", "keyboard", "mouse", "ssd", "hard drive",
    "graphics card", "gpu", "ram", "memory",
    "motherboard", "processor", "cpu"
]

print("Scanning metadata for computer-related products...")

matched_asins = set()
scanned = 0

with gzip.open(meta_file, "rt", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        scanned += 1

        asin = data.get("asin")
        title = (data.get("title") or "").lower()
        categories = " ".join(data.get("category", [])).lower()

        text_blob = title + " " + categories

        if any(keyword in text_blob for keyword in KEYWORDS):
            if asin:
                matched_asins.add(asin)

        if scanned % 500_000 == 0:
            print(f"Scanned {scanned:,} records...")

print("\nScan complete.")
print("Total metadata records scanned:", scanned)
print("Total computer-related ASINs found:", len(matched_asins))

with open(output_file, "w") as f:
    for asin in matched_asins:
        f.write(asin + "\n")

print("\nSaved ASIN list to:", output_file)