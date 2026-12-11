"""One line, three ingredients, tastes expensive.

Gnocchi, butter, sage. The trick is refusing to boil: the gnocchi fry
undisturbed so they crust gold while the butter browns around them, and
the sage goes in only at the end so it crisps instead of burning.
"""

import os
import re

ENTRY = (
    "Skip boiling: fry 500g gnocchi undisturbed in 60g foaming butter "
    "4 minutes, flip once, add 12 sage leaves 30 seconds"
    "—crisp gold pillows, nutty brown butter."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no stray or doubled spaces")
    text.encode("utf-8")  # gate reads UTF-8; fail here, not there
    # Exactly three ingredients named, and the trick smuggles in no fourth.
    lowered = text.lower()
    for ingredient in ("gnocchi", "butter", "sage"):
        if ingredient not in lowered:
            raise ValueError(f"missing ingredient: {ingredient}")
    for fourth in ("salt", "lemon", "garlic", "parmesan", "oil"):
        # Word boundaries: "boiling" must not trip the "oil" check.
        if re.search(rf"\b{fourth}\b", lowered):
            raise ValueError(f"fourth ingredient sneaked in: {fourth}")
    return text


def main() -> None:
    text = validate(ENTRY)
    targets = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    written = []
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)
            written.append(target)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(f"{len(text)} chars -> {', '.join(written)}")


if __name__ == "__main__":
    main()
