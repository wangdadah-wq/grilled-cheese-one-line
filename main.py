import os

LINE = (
    "Mayo the outsides of two thick sourdough slices, fill with 60g grated "
    "sharp cheddar and Gruyère, griddle low 4 minutes a side to mahogany, "
    "then rest upright 1 minute so steam can't sog the crust."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
