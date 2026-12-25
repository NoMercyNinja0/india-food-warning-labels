"""Sorts products into food types that people recognise, using Open Food Facts' category tags.

The rules are checked from top to bottom and the first match wins, so specific types
("Protein & cereal bars") come before broad ones ("Sweets & mithai").
"""
import re

RULES = [
    ("Cooking oils", r"vegetable-oils|en:oils\b|olive-oils|mustard-oils?"),
    ("Atta, rice, dal & flour", r"en:flours|wheat-flours|cereal-flours|en:rices|basmati"),
    ("Protein & cereal bars", r"protein-bars|cereal-bars|energy-bars|granola-bars"),
    ("Protein powders", r"protein-powders|whey|protein-shakes|bodybuilding-supplements|creatine|meal-replacement"),
    ("Tea & coffee", r"en:teas|coffees|tea-bags|green-teas|instant-coffee|chicory"),
    ("Milk", r"milk-substitutes|plant-based-milk|soy-milk|almond-based-drinks|oat-based-drinks"),
    ("Flavoured milk & lassi", r"flavoured-milks|dairy-drinks|lassi|milkshakes|buttermilk|chaas"),
    ("Soft & energy drinks", r"sodas|carbonated-drinks|soft-drinks|energy-drinks|iced-teas|flavou?red-waters"),
    ("Fruit juices & drinks", r"juices|nectars|fruit-based-beverages|coconut-waters|sweetened-beverages"),
    ("Drink powders", r"beverage-preparations|instant-beverages|chocolate-powders|cocoa-powders|malted|drink-mixes|powdered-drinks"),
    ("Noodles & instant pasta", r"instant-noodles|instant-pasta|en:noodles\b"),
    ("Ice cream", r"ice-cream|frozen-desserts|kulfi"),
    ("Breakfast cereals", r"breakfast-cereals|mueslis|granola|cereal-flakes|rolled-oats|oat-flakes|porridge"),
    ("Chocolate", r"en:chocolates|chocolate-candies|chocolate-bars|bars-covered-with-chocolate|dark-chocolate|bonbons"),
    ("Protein & cereal bars", r"^(?!.*confectioner).*en:bars\b"),
    ("Cakes & rusks", r"en:cakes|muffins|pastries|rusks|brownies|croissants|pound-cakes|swiss-rolls|donuts"),
    ("Biscuits & cookies", r"en:biscuits|cookies|crackers|wafers|shortbread"),
    ("Chips & crisps", r"en:crisps|chips-and-fries|potato-crisps|corn-chips|tortilla-chips|nachos|banana-chips|en:Chips"),
    ("Nuts, seeds & dry fruit", r"en:nuts\b|dried-fruits|en:dates|raisins|en:seeds|almonds|cashew|walnuts|en:peanuts|trail-mix|[Dd]ry[- ][Ff]ruit|pistachio"),
    ("Namkeen & salty snacks", r"[Nn]amkeen|bhujia|papad|savoury-snacks|salty-snacks|popcorn|salted-snacks|makhana|fox-nuts|roasted-chickpeas|extruded"),
    ("Cheese & paneer", r"en:cheeses|paneer"),
    ("Curd & yogurt", r"yogurt|en:curd|dahi|skyr"),
    ("Pickles & chutneys", r"pickle|chutney|achar"),
    ("Sauces & ketchup", r"ketchup|en:sauces|mayonnaise|dressings|en:dips|cooking-paste|vinegars"),
    ("Honey, sugar & syrups", r"honeys|sweeteners|en:sugars|syrups|jagger"),
    ("Nut butters, jams & spreads", r"nut-butter|peanut-butter|legume-butters|chocolate-spreads|hazelnut-spreads|cocoa-and-hazelnuts|jams|sweet-spreads|marmalade"),
    ("Sweets & mithai", r"en:candies|confectioner|chewing-gum|[Gg]ulab|mithai|indian-sweets|halva|laddu|barfi|gummi|lollipops|chikki|sweet-snacks"),
    ("Butter & ghee", r"en:butters|ghee|clarified-butter|milkfat|animal-fats|margarine|spreadable-fats"),
    ("Milk", r"en:milks\b|milks-liquid"),
    ("Bread & roti", r"en:breads|flatbreads|chapati|paratha|tortillas|buns|special-breads"),
    ("Spices & masalas", r"spice|masala|herbs|en:salts|asafoetida|turmeric|chili|cumin|baking-powder|pastry-helpers|yeasts"),
    ("Ready meals & mixes", r"en:meals|soups|ready-to-|dessert-mixes|cake-mixes|cooking-helpers|dosa|idli|batter"),
    ("Atta, rice, dal & flour", r"flours|rices|legume|pulses|lentils|cereal-grains|dals|besan|semolina|vermicelli|pastas|poha|millets|quinoa"),
]
RULES = [(name, re.compile(pattern)) for name, pattern in RULES]

# Drinks get lower limits than solid food, because people have far more than 100 ml at a time.
DRINKS = ["Soft & energy drinks", "Fruit juices & drinks", "Flavoured milk & lassi"]

# Plain ingredients that any real rule would need to exempt (you cannot make low-fat ghee),
# plus powders, which are mixed with milk or water before anyone drinks them.
LEFT_OUT = [
    "Tea & coffee", "Drink powders", "Protein powders", "Honey, sugar & syrups", "Butter & ghee",
    "Milk", "Cooking oils", "Spices & masalas", "Atta, rice, dal & flour", "Nuts, seeds & dry fruit",
]


def food_type(category_tags, kcal=None):
    """Return the food type for a product, or None if no rule matches."""
    if not isinstance(category_tags, str):
        return None
    for name, pattern in RULES:
        if pattern.search(category_tags):
            # Nothing ready to drink has 150 kcal in 100 ml: that is a powder or a concentrate.
            if name in DRINKS and kcal is not None and kcal > 150:
                return "Drink powders"
            return name
    return None
