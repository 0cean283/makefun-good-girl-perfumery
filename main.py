import os

# Inspired-by kitchen perfumery recipe, 1000 characters at most.
# Uses only the public Good Girl notes named in the bounty brief.
RECIPE = """Good Girl, Inspired (30 g parfum, personal use only)
On a 0.01 g scale, weigh into a clean glass bottle:
perfumer's alcohol 24.00 g. Base first: tonka bean absolute
1.00 g, vanilla absolute 1.00 g, cacao absolute 0.80 g. Heart:
tuberose absolute 1.30 g, jasmine sambac absolute 1.10 g. Top:
coffee CO2 extract 0.60 g, bitter almond oil (FCF) 0.20 g.
Warm the sealed bottle in a hand-hot water bath 10 minutes, swirl
until dissolved, then rest 24 hours and swirl again. Macerate
sealed, dark and cool for 4 weeks, shaking gently daily in week 1;
then chill 48 hours and filter through an unbleached coffee filter
into a spray bottle. Cure 1 more week before wearing.
Safety: check each supplier's SDS/IFRA limit first; patch-test one
spray on the inner elbow and wait 24-48 hours, stopping if redness
or itching occurs. Keep off broken skin and eyes, away from flame
and children; do not ingest or sell as the original.
"""

assert len(RECIPE) <= 1000, len(RECIPE)
for note in ("almond", "coffee", "tuberose", "jasmine sambac",
             "tonka", "cacao", "vanilla"):
    assert note in RECIPE.lower(), note


def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    write_entry()
