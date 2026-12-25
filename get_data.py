"""Downloads Open Food Facts' full data and keeps the products sold in India.

The full file is about 1.6 GB (12 GB unpacked), so it is read as a stream and never unpacked to disk.
Run it with:  python get_data.py
You only need this to refresh the data. The result is already in data/india_products.csv.gz.
"""
import csv
import gzip
import re
import sys
import urllib.request

URL = "https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz"
OUT = "data/india_products.csv.gz"

# column in the full file -> shorter name used in this project
COLUMNS = {
    "code": "code",
    "product_name": "name",
    "brands": "brand",
    "categories_tags": "categories",
    "energy-kcal_100g": "kcal",
    "fat_100g": "fat",
    "saturated-fat_100g": "sat_fat",
    "carbohydrates_100g": "carbs",
    "sugars_100g": "sugar",
    "fiber_100g": "fibre",
    "proteins_100g": "protein",
    "salt_100g": "salt",
    "nova_group": "nova",
    "additives_n": "additives_n",
    "additives_tags": "additives",
    "unique_scans_n": "scans",
    "last_modified_datetime": "last_edited",
}

PALM = re.compile(r"palm(?!\s*(?:sugar|jaggery|candy|syrup))")
OTHER = (r"(?:sunflower|rice ?bran|cotton ?seed|ground ?nut|peanut|corn|maize|coconut|canola|rapeseed|olive|mustard|"
         r"sesame|gingelly|safflower|soya? ?bean|soya)")
OTHER_OIL = re.compile(rf"{OTHER}\s+(?:refined\s+)?(?:oil|fat)|\boils?\s*[(\[{{:][^)\]}}]{{0,120}}\b{OTHER}")
SOME_OIL = re.compile(r"\boils?\b|vegetable fat|hydrogenated|vanaspati|shortening|margarine|interesterified")


def oil_on_label(ingredients):
    """Which oil the ingredient list names: palm, other, not named, or none. Blank if there is no list."""
    text = ingredients.lower()
    if not text:
        return ""
    if PALM.search(text):
        return "palm"
    if OTHER_OIL.search(text):
        return "other"
    return "not named" if SOME_OIL.search(text) else "none"


def main(source):
    if source.startswith("http"):
        request = urllib.request.Request(source, headers={"User-Agent": "india-food-warning-labels/1.0"})
        raw = urllib.request.urlopen(request)
    else:
        raw = open(source, "rb")
    rows = kept = 0
    with gzip.open(raw, "rb") as lines, gzip.open(OUT, "wt", encoding="utf-8", newline="") as out:
        header = lines.readline().decode("utf-8").rstrip("\n").split("\t")
        where = {name: i for i, name in enumerate(header)}
        writer = csv.writer(out)
        writer.writerow(list(COLUMNS.values()) + ["oil"])
        for line in lines:
            rows += 1
            if b"en:india" not in line:  # quick check first, it skips 99% of the file
                continue
            values = line.decode("utf-8", "replace").rstrip("\n").split("\t")
            if "en:india" not in values[where["countries_tags"]].split(","):
                continue
            writer.writerow([values[where[c]] for c in COLUMNS] + [oil_on_label(values[where["ingredients_text"]])])
            kept += 1
    print(f"{rows:,} products in the full data, {kept:,} sold in India, saved to {OUT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else URL)
