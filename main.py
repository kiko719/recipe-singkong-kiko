"""Cassava in split coconut caramel — one-line recipe entry.

Gate-approved line (156/160): three ingredients, one trick.
The trick is sequence, not garnish: steam the cassava, chill it
uncovered so the surface dries and firms, then sear it in the oil
that splits out of coconut milk reduced with palm sugar. The fat
for the sear is therefore produced by the sauce itself, so no
fourth ingredient (butter, oil, salt) ever enters the pan.
Standard library only; writes /output/entry.txt.
"""

import os

# Cooking order is the recipe: heat, rest, reduce, sear.
STAGES = (
    "Steam 500g peeled 5cm cassava chunks 25 min",
    "fridge uncovered 6h",
    "low-reduce 200ml coconut milk + 60g palm sugar till amber oil splits",
    "sear cassava glossy",
)

INGREDIENTS = ("cassava", "coconut milk", "palm sugar")
FORBIDDEN = ("salt", "butter", "garlic", "cream", "vanilla", "egg")
TRICK_MARKERS = ("fridge uncovered", "amber oil splits", "5cm", "low-reduce")
# Quantities are part of the gate text: 500g cassava against 200ml
# coconut milk and 60g palm sugar is the ratio that lets the oil
# split before the caramel scorches, so guard them explicitly.
QUANTITIES = ("500g", "200ml", "60g", "25 min", "6h")


def assemble(stages=STAGES):
    """Join the stages the way a cook reads them: comma, semicolon, comma."""
    return f"{stages[0]}, {stages[1]}; {stages[2]}, {stages[3]}."


def check(line):
    """Reject anything that breaks the brief before it reaches the judge."""
    line = " ".join(line.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"length {len(line)} outside 1-160")
    if not line.isascii():
        raise ValueError("line must be ASCII only")
    lowered = line.lower()
    for name in INGREDIENTS:
        if name not in lowered:
            raise ValueError(f"ingredient missing: {name}")
    words = {w.strip(",:.;") for w in lowered.split()}
    for extra in FORBIDDEN:
        if extra in words:
            raise ValueError(f"fourth ingredient named: {extra}")
    for marker in TRICK_MARKERS:
        if marker not in lowered:
            raise ValueError(f"trick marker missing: {marker}")
    for amount in QUANTITIES:
        if amount not in lowered:
            raise ValueError(f"quantity missing: {amount}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("exactly one sentence, ending in a full stop")
    return line


def emit(line, path="/output/entry.txt"):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return line


if __name__ == "__main__":
    emit(check(assemble()))
