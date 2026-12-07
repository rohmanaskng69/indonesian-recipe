# main.py — One Perfect Dish: Ikan Bakar Jimbaran
#
# Written for make.fun's "One Perfect Dish: The Indonesian Recipe Bounty"
# (u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3).
# The program writes one concrete Indonesian recipe — the dish, its
# ingredients with amounts, and clear steps a home cook can follow —
# to /output/entry.txt (the text the judge compares), and prints the
# same text to stdout. The recipe is fixed: no randomness, no network,
# no input files, so every run produces byte-identical output.
#
# Dish: Ikan Bakar Jimbaran — Balinese grilled red snapper with raw
# sambal matah. Chosen because the field is flooded with nasi goreng,
# rendang and soto; a Jimbaran beach grill is distinct, fast (30 min),
# and unmistakably Indonesian: turmeric-tamarind marinade, coconut-husk
# coals, and a raw shallot-lemongrass sambal spooned over charred fish.
#
# Usage: python3 main.py

import os

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

TITLE = "Ikan Bakar Jimbaran — Balinese Grilled Snapper with Sambal Matah"
META = "Serves 2 · 30 minutes"

INGREDIENTS = [
    "1 whole red snapper (about 700 g), cleaned and scored",
    "2 tsp ground turmeric, 1 tsp tamarind paste, 2 garlic cloves, 1 tsp salt",
    "2 tbsp coconut oil",
    "Sambal matah: 6 shallots, 3 red bird's-eye chillies, 2 lemongrass stalks, "
    "4 kaffir lime leaves, 1 lime, 3 tbsp hot coconut oil, a pinch of salt",
]

STEPS = [
    "Rub the fish with turmeric, tamarind, garlic and salt; rest 15 minutes.",
    "Grill over medium-hot coconut-husk coals (or a hot grill) 6 minutes a "
    "side, until the skin blisters black at the edges and the flesh flakes "
    "cleanly off the bone.",
    "Slice shallots, chillies, lemongrass and lime leaves fine; toss with "
    "lime juice, salt and hot oil until fragrant.",
    "Spoon the raw sambal over the fish and serve at once, with steamed rice.",
]

CLOSING = (
    "Smoky charred skin, sweet flesh, sambal smelling of lime leaf and "
    "lemongrass — Jimbaran on a plate."
)


def render() -> str:
    """Render the recipe as one text, 1-1000 characters for the gate."""
    lines = [TITLE, META, "", "Ingredients:"]
    lines += ["- " + item for item in INGREDIENTS]
    lines += ["", "Steps:"]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += ["", CLOSING]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = render()
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(OUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local runs without a writable /output still get the text beside
        # the script; the sandbox run always writes /output/entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
