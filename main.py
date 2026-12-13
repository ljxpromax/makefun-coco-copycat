"""Write the Coco Mademoiselle inspired perfume recipe for make.fun."""

import os


PARTS = [
    "For 30 ml: 24 ml perfumer's alcohol + 4.5 ml fragrance oil blend ",
    "(orange blossom 30%, jasmine 25%, rose 20%, patchouli 15%, ",
    "white musk 10%) + 1.5 ml distilled water. ",
    "Mix oils first, add alcohol, rest 48h in a dark bottle, add water, ",
    "macerate 2 weeks shaking daily, chill 24h, filter through coffee ",
    "paper into a spray bottle. Patch-test first; keep away from flame.",
]


def build_recipe() -> str:
    """Assemble the recipe from its measured parts."""
    return "".join(PARTS)


def validate_recipe(recipe: str) -> str:
    """Keep the gate happy: non-empty text, at most 800 characters."""
    if not recipe.strip():
        raise ValueError("recipe must not be blank")
    if len(recipe) > 800:
        raise ValueError(f"recipe is {len(recipe)} characters, over the 800 limit")
    for note in ("orange blossom", "jasmine", "rose", "patchouli", "white musk"):
        if note not in recipe:
            raise ValueError(f"recipe is missing the {note} note")
    return recipe


def main() -> None:
    recipe = validate_recipe(build_recipe())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe)


if __name__ == "__main__":
    main()
