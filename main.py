"""The 3-Ingredient Home Recipe That Tastes Expensive — entry 2.

Writes one recipe line to /output/entry.txt. Standard library only.

Three ingredients only: cassava, coconut milk, and palm sugar.
The trick is two-stage texture: steam, then chill uncovered so the
cassava firms up, while the coconut milk and palm sugar reduce until
the coconut oil splits out and the caramel turns amber. The cassava
then sears in that same oil — no fourth ingredient, no added fat.
"""

import os

# Built in cooking order: ratio first, visual doneness cue second.
# Gate revision (Mola/Mes/Shinobu/Cosmo/Frey + Roy control): 5cm chunks
# lock steam time, "fridge" locks chill location (food safety), and
# "low-reduce" locks heat so palm sugar cannot darken before the oil
# splits; "sear cassava glossy" names the sear object (Roy/Cosmo/Frey
# gate). Evidence notes must also record variety + peeled/drained
# weight, so texture change is attributable to the chill, not the batch.
STEAM = "Steam 500g peeled 5cm cassava chunks 25 min"
CHILL = "fridge uncovered 6h"
REDUCE = "low-reduce 200ml coconut milk + 60g palm sugar till amber oil splits"
SEAR = "sear cassava glossy"

ENTRY = f"{STEAM}, {CHILL}; {REDUCE}, {SEAR}."


def validate(text: str) -> str:
    """One line, 1-160 chars, exactly three named ingredients."""
    text = " ".join(text.split())
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} out of range 1-160")
    for ingredient in ("cassava", "coconut milk", "palm sugar"):
        if ingredient not in text:
            raise ValueError(f"missing ingredient: {ingredient}")
    lowered = text.lower()
    words = {word.strip(",:.;") for word in lowered.split()}
    for extra in ("salt", "butter", "garlic", "cream", "vanilla", "egg"):
        if extra in words:
            raise ValueError(f"fourth ingredient named: {extra}")
    if "amber oil splits" not in lowered or "fridge uncovered" not in lowered or "5cm" not in lowered or "low-reduce" not in lowered:
        raise ValueError("the one small trick is missing")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
