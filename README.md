# How many Indian packaged foods would get a warning label?

In November 2026, India's Supreme Court told the food regulator to put separate **High Fat**, **High Sugar** and **High Salt** signs on the front of food packs ([ThePrint](https://theprint.in/health/sc-settles-food-label-debate-separate-warnings-for-high-fat-sugar-salt-4-month-deadline-for-fssai/3109975/)). How much counts as "high" is not decided yet.

This project takes real data on 3,216 packaged foods and drinks sold in India and checks what would happen with the limits the UK and Chile already use.

**[Open the interactive page](https://nomercyninja0.github.io/india-food-warning-labels/)** to move the limits yourself and look up a product.

[![A shelf of 100 packs, 74 of them with red warning signs, next to sliders for the limits](charts/0_page.png)](https://nomercyninja0.github.io/india-food-warning-labels/)

## What it found

- **74% of the packs would get at least one warning** with the UK's limits, and 88% with Chile's.
- **Fat is the most common warning.** With UK limits, 55% of packs are high in saturated fat, 35% in sugar and 24% in salt.
- **Palm oil is part of the reason.** Chips made with palm oil have about three times the saturated fat of chips made with another oil.
- **Healthy-sounding biscuits do not escape.** Digestive, oats, multigrain and similar biscuits have less sugar, but 92% would still get a warning.
- **One in five ultra-processed packs would show no warning**, mostly packaged bread, breakfast cereals and soft drinks.
- **A computer can often spot ultra-processed food from the nutrition table alone.** It was right 83% of the time on brands it had never seen. Always guessing the same answer is right 62% of the time.

![Share of packs with each warning, UK and Chile limits](charts/1_warnings.png)

![Share of each food type with a warning](charts/3_food_types.png)

![Saturated fat in chips, namkeen and biscuits with palm oil and with another oil](charts/4_palm_oil.png)

![Healthy-sounding biscuits compared with other biscuits](charts/5_healthy_biscuits.png)

All the steps, with the code, are in [`analysis.ipynb`](analysis.ipynb).

## The link with Open Food Facts

The data comes from [Open Food Facts](https://world.openfoodfacts.org), a free food database. Its software reads ingredient lists, but it did not know many words used on Indian packs, such as *chana dal*, *vanaspati* or *contains permitted natural colour*.

Venu sent in two fixes for that, and both were accepted in December 2026: [Indian ingredient names](https://github.com/openfoodfacts/openfoodfacts-server/pull/15802) and [flavour and colour phrases](https://github.com/openfoodfacts/openfoodfacts-server/pull/15814). This project measures what they changed. Out of 7,847 Indian labels, **1,282 are now read better and none is read worse**.

![Ingredients the software did not recognise, before and after the fixes](charts/6_label_reader.png)

## Run it yourself

```
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

It runs in about a minute, and the data is already here. You can also [run it in Google Colab](https://colab.research.google.com/github/NoMercyNinja0/india-food-warning-labels/blob/main/analysis.ipynb), with nothing to install. To fetch fresh data instead, run `python get_data.py` (it reads a 1.6 GB file).

| File | What it does |
|---|---|
| `analysis.ipynb` | The whole analysis, step by step |
| `get_data.py` | Picks the products sold in India out of the full Open Food Facts data |
| `food_types.py` | Sorts products into types such as "Biscuits & cookies" |
| `plots.py` | Draws the charts |
| `data/` | The data, explained in its own README |
| `docs/` | The [interactive page](https://nomercyninja0.github.io/india-food-warning-labels/) |
| `label_reader/` | How the label reading test was run |

## How far can you trust it?

- Volunteers choose which products to scan, so this is not a perfect sample of every shop. Counted six other ways, the 74% stays between 62% and 80%.
- Volunteers type the numbers in. Impossible ones were removed, but a believable mistake can stay.
- India's own limits, and its list of exempt foods, are not decided. Chile's law also skips foods with nothing added, such as plain paneer. Here they are counted.
- The sorting into food types was right for 95 of 100 random products. The check is in `data/food_type_check.csv`.
- This is a data project, not health advice.

## How it was made

Venu Anand A made this project in December 2026 with the help of Claude, an AI from Anthropic. The two Open Food Facts fixes were also made with Claude's help, as their pull requests say.

## Licence

The code is under the [MIT licence](LICENSE), except `label_reader/`, which uses Open Food Facts' own code and is under [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html). The data is from Open Food Facts, under the [Open Database Licence](https://opendatacommons.org/licenses/odbl/1-0/).
