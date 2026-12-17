"""Cold-email formula that earns a reply by proving homework first.

The trick is not cleverness, it is specificity. A prospect ignores
generic praise, but pauses when a stranger names the exact leak in
their funnel, prices that leak with an oddly precise monthly figure,
and offers one tiny repair that demands no scary sacrifice in return.
Name, observed detail, priced quiet loss, tiny fix, no feared
trade-off: five slots, one breath, nothing wasted on flattery.
"""

import os
from pathlib import Path


ENTRY = (
    "Formula: [Name], saw [site detail] costing ~[odd $]/mo in "
    "[quiet loss]; [tiny fix], no [feared trade-off]. "
    "Example: Maya, saw BrightCart's abandoned-trial emails end "
    "day 9 of 14 costing ~$3,847.19/mo in silent trial churn; "
    "one day-11 reactivation nudge, no discounts."
)

FORMULA_SLOTS = (
    "[Name]",
    "[site detail]",
    "[odd $]",
    "[quiet loss]",
    "[tiny fix]",
    "[feared trade-off]",
)

EXAMPLE_PROOF = ("Maya", "BrightCart", "$3,847.19", "day-11")


def validate_entry(text):
    """Check the one-line gate and that every slot is present."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    words = text.split()
    assert len(words) < 40, f"entry has {len(words)} words, gate is under 40"
    for slot in FORMULA_SLOTS:
        assert slot in text, f"missing formula slot: {slot}"
    for proof in EXAMPLE_PROOF:
        assert proof in text, f"example does not follow formula: {proof}"
    assert text.startswith("Formula: "), "entry must open with the formula"
    assert " Example: " in text, "entry must carry a worked example"
    check_example_fills_slots(text)
    return len(text), len(words)


def check_example_fills_slots(text):
    """Verify the example replaces every bracket with concrete detail."""
    formula_part, _, example_part = text.partition(" Example: ")
    assert example_part, "worked example is empty"
    assert "[" not in example_part and "]" not in example_part, (
        "example still contains unfilled bracket slots"
    )
    assert formula_part.count("[") == len(FORMULA_SLOTS), (
        "formula must declare exactly its six slots"
    )
    assert "~$" in example_part and "/mo" in example_part, (
        "example must price the quiet loss per month"
    )
    assert "; " in example_part and ", no " in example_part, (
        "example must pair the tiny fix with no feared trade-off"
    )
    density = len(example_part) / max(len(formula_part), 1)
    assert 0.5 < density < 2.5, f"example/formula ratio off: {density:.2f}"
    return density


def write_entry(text, output_dir):
    """Write the entry, newline-terminated, into the output directory."""
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main():
    char_count, word_count = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = write_entry(ENTRY, output_dir)
    print(f"characters: {char_count}")
    print(f"words: {word_count}")
    print(f"path: {target}")


if __name__ == "__main__":
    main()
