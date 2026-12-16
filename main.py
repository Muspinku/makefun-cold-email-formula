"""The Cold-Email Subject Line Formula: proof, leak, tiny fix.

A busy stranger opens what proves the sender actually looked, names
the money quietly leaking, and removes the trade-off they fear.
Five slots, refillable for any recipient or offer.
"""

import os

ENTRY = (
    "Formula: [Name], saw [site detail] costing ~[odd $]/mo in "
    "[quiet loss]; [tiny fix], no [feared trade-off]. Example: Maya, "
    "saw BrightCart's abandoned-trial emails end day 9 of 14 costing "
    "~$3,847.19/mo in silent trial churn; one day-11 reactivation "
    "nudge, no discounts."
)

GATE_MAX_CHARS = 280
GATE_MAX_WORDS = 39


def check_entry() -> None:
    """Fail loudly if the formula ever breaks the gate."""
    assert 1 <= len(ENTRY) <= GATE_MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= GATE_MAX_WORDS, len(ENTRY.split())
    assert "\n" not in ENTRY
    for slot in ("[Name]", "[site detail]", "[odd $]", "[quiet loss]",
                 "[tiny fix]", "[feared trade-off]"):
        assert slot in ENTRY, slot
    for filled in ("Maya", "day 9 of 14", "$3,847.19/mo",
                   "silent trial churn", "day-11 reactivation nudge",
                   "no discounts"):
        assert filled in ENTRY, filled
    assert ENTRY.startswith("Formula: [Name], saw [site detail]")
    assert ENTRY.endswith("no discounts.")


def main() -> None:
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    words = len(ENTRY.split())
    print(f"wrote {len(ENTRY)} characters, {words} words to {path}")


if __name__ == "__main__":
    main()
