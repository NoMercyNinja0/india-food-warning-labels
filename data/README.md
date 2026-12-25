# The data

Everything here comes from [Open Food Facts](https://world.openfoodfacts.org), a food database made by volunteers, and is under the [Open Database Licence](https://opendatacommons.org/licenses/odbl/1-0/). Anyone can use it, as long as they credit Open Food Facts and share changed versions under the same licence.

## `india_products.csv.gz`

The 27,068 products sold in India, from the full data of 24 December 2026. One row per product. Nutrition is per 100 g or 100 ml.

| Column | Meaning |
|---|---|
| `code` | Barcode. `https://world.openfoodfacts.org/product/<code>` opens the product |
| `name`, `brand` | As typed in by volunteers |
| `categories` | Open Food Facts' category tags |
| `kcal`, `fat`, `sat_fat`, `carbs`, `sugar`, `fibre`, `protein`, `salt` | Calories, then grams |
| `nova` | How processed it is, 1 to 4. 4 is ultra-processed |
| `additives_n`, `additives` | How many additives the label lists, and which |
| `scans` | How many people scanned it |
| `last_edited` | When the entry last changed |
| `oil` | The oil the ingredient list names: `palm`, `other`, `not named` (it only says "vegetable oil"), or `none`. Blank if there is no list |

## `food_type_check.csv`

100 random products, read one by one, to see if `food_types.py` put them in the right type.

## `label_reader_results.csv.gz`

One row for each of the 7,847 labels with an ingredient list in English. It shows how many ingredients Open Food Facts' software found, how many it could not read, and how many additives it found: before the two accepted fixes (`_before`), now (`_now`), and with a [third fix](https://github.com/openfoodfacts/openfoodfacts-server/pull/15992) that is waiting for review (`_next`).
