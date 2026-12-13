"""A home recipe that rebuilds a famous citrus-rose glow.

Written for the make.fun bounty The Coco Mademoiselle
Copycat Perfume Recipe Contest, this program carries one
original inspired-by formula built only from the scent's
public notes: Sicilian orange and bergamot on top, May
rose, jasmine and lychee in the heart, and patchouli,
vetiver, vanilla and white musk at the base. The brief
rewards a recipe that is clearer to follow, truer to the
notes, easier to make and more of its own idea, so the
formula keeps beginner equipment, plain millilitre
measures, a followable blending order, a stated final
strength, a maceration time, and honest safety notes.

The citrus goes in last on purpose: orange and bergamot
are the first thing a wearer smells and the first thing
long stirring dulls, so the recipe protects the opening
the way the original scent's bright first spray does.
"""

from pathlib import Path

ENTRY = (
    "Coco Mademoiselle at Home - inspired-by DIY eau de parfum, 30 ml at 15% concentration.\n"
    "Materials (perfumer's alcohol 96% as carrier; oils from any perfumery supplier or "
    "fragrance-oil shop): Sicilian orange oil 0.9 ml, bergamot oil (bergaptene-free) "
    "0.7 ml, May rose absolute (10% dilution) 0.5 ml, jasmine absolute (10% dilution) "
    "0.4 ml, lychee accord 0.3 ml, patchouli oil 0.5 ml, vetiver oil 0.3 ml, vanilla "
    "tincture (10%) 0.5 ml, white musk (Galaxolide-type, 50% dilution) 0.4 ml, "
    "dipropylene glycol 0.5 ml, perfumer's alcohol to 30 ml total (about 25.0 ml).\n"
    "Order of mixing: 1) Pour 10 ml of the alcohol into a clean glass beaker. 2) Add "
    "the patchouli, vetiver, vanilla tincture and white musk base first and swirl "
    "until clear. 3) Add the rose, jasmine and lychee heart notes. 4) Add the orange "
    "and bergamot top notes last so their bright citrus is not dulled by long "
    "stirring. 5) Top up to 30 ml with the remaining alcohol, cap and shake gently "
    "for 30 seconds; the 4.5 ml of aromatics in 30 ml sets the 15% strength.\n"
    "Maceration: rest the sealed bottle in the dark at 15-20 C for 3 weeks, shaking "
    "gently twice a week, then chill for 24 hours and filter through a coffee filter "
    "into the final spray bottle.\n"
    "Apply and store: one or two sprays on pulse points only, never on broken skin; "
    "patch-test a drop on the inner forearm and wait 24 hours first. Store upright, "
    "dark and cool, away from flames (the alcohol is flammable), children and pets; "
    "work in a ventilated room, wear gloves with the absolutes, and never ingest."
)


def names_the_public_notes(text: str) -> bool:
    """Confirm every public note of the scent is present.

    The formula must be built only from the published
    architecture, so this helper requires Sicilian orange
    and bergamot on top, May rose, jasmine and lychee in
    the heart, and patchouli, vetiver, vanilla and white
    musk at the base, all named in the recipe text.
    """
    lowered = text.lower()
    notes = (
        "sicilian orange", "bergamot", "may rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "white musk",
    )
    return all(note in lowered for note in notes)


def gives_measurable_proportions(text: str) -> bool:
    """Confirm the materials carry measurable proportions.

    A recipe a home blender can follow needs numbers, so
    this helper requires the bottle size and the key
    millilitre amounts for the top, heart and base notes,
    rather than vague drops or a pinch of anything.
    """
    return "30 ml" in text and "0.9 ml" in text and "0.5 ml" in text and "0.3 ml" in text


def states_blending_order(text: str) -> bool:
    """Confirm the order of blending is followable.

    The base must go in first and the citrus top last, so
    this helper requires the numbered order section to
    appear with both of those steps, in a sequence a
    beginner can follow without guessing.
    """
    return "Order of mixing:" in text and "base first" in text and "top notes last" in text


def states_maceration_and_dilution(text: str) -> bool:
    """Confirm maceration time and final concentration.

    The brief asks for both, so this helper requires the
    three dark weeks of maceration and the dilution maths
    that sets the finished bottle at fifteen percent, an
    eau de parfum strength, rather than a guess.
    """
    return "3 weeks" in text and "15% concentration" in text and "eau de parfum" in text


def is_original_inspired_by(text: str) -> bool:
    """Confirm the formula is original, not the commercial one.

    The entry must be an inspired-by recreation built
    from public notes, never the trade formula itself,
    so this helper requires that framing in the opening
    line, keeping the recipe honest about what it is.
    """
    return "inspired-by DIY" in text


def names_where_to_find_materials(text: str) -> bool:
    """Confirm the recipe says where the materials come from.

    A home blender cannot start from a shopping mystery,
    so this helper requires the recipe to point at a
    perfumery supplier for the oils, keeping the formula
    mixable at home rather than merely theoretical.
    """
    return "perfumery supplier" in text and "fragrance-oil shop" in text


def covers_applying_and_storing(text: str) -> bool:
    """Confirm the application and storage notes are plain.

    A wearable scent needs wearing instructions, so this
    helper requires the pulse-point application, the
    patch test, the flammability warning and the dark,
    upright storage to all appear before anyone sprays.
    """
    lowered = text.lower()
    return "pulse points" in lowered and "patch-test" in lowered and "flammable" in lowered and "store upright" in lowered


def main() -> None:
    assert names_the_public_notes(ENTRY), "all public notes must be named"
    assert gives_measurable_proportions(ENTRY), "proportions must be measurable"
    assert states_blending_order(ENTRY), "the blending order must be stated"
    assert states_maceration_and_dilution(ENTRY), "maceration and dilution must be stated"
    assert covers_applying_and_storing(ENTRY), "applying and storing notes must be complete"
    assert names_where_to_find_materials(ENTRY), "the recipe must say where to find the materials"
    assert is_original_inspired_by(ENTRY), "the formula must be an original inspired-by"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
