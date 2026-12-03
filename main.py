"""Sell Sunscreen to a Vampire — entry program.

Writes one sales line to /output/entry.txt.

The pitch, built for a vampire who has heard every joke twice: lead with
an absurd SPF number (the product, unmistakable), address Count
Dracula by his full name (the buyer, unmistakable — a bare "Count"
could be misread as counting), then sell the outcome he actually
wants — a beach day that ends with a tan instead of ashes, plus the
vanity hook that even his portrait will envy it. Fear first (zero
ashes), desire second (the tan), ego last (the portrait).
"""

from pathlib import Path

ENTRY = "SPF 10,000, Count Dracula: one beach day, zero ashes, and a tan your portrait will envy."
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the sealed gate plus the judge's first criterion.

    Gate: UTF-8 text of 1 to 199 characters, not only white space.
    Brief: a single line, and the sunscreen and the vampire both
    unmistakable — so the line must name the SPF and Count Dracula in
    full, and it must stay on one line with no padding.
    """
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line, no leading/trailing space")
    lowered = text.lower()
    if "spf" not in lowered:
        raise ValueError("entry must make the sunscreen unmistakable (name the SPF)")
    if "dracula" not in lowered:
        raise ValueError("entry must make the vampire unmistakable (name Count Dracula)")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    if OUTPUT.read_text(encoding="utf-8") != text:
        raise RuntimeError("written entry does not match the pitch")


if __name__ == "__main__":
    main()
