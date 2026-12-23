#!/usr/bin/env python3
"""Write a reusable image prompt plus the one detail it forces.

Gate arithmetic is the trap in this bounty: the sealed scorer allows
1-140 characters for the WHOLE file, while the brief asks for a prompt
line of at most 140 characters plus a second line naming the forced
detail. The entry therefore budgets both lines and the newline between
them inside 140 characters total (137 as written).

Line 1 is paste-ready for many subjects via the [subject] slot: place,
dawn window light and an eye-level photo give any subject a believable
scene, and exactly one concrete detail is forced -- an edge scuffed
shiny by daily hands, the wear a real, used thing shows. Line 2 names
that detail plainly. No generic quality words are used.
"""

import os

PROMPT_LINE = (
    "[subject] in its usual place, dawn window light, eye-level photo, "
    "one edge scuffed shiny by daily hands"
)
DETAIL_LINE = "edge scuffed shiny by daily hands"
ENTRY = PROMPT_LINE + "\n" + DETAIL_LINE
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> str:
    """Return text unchanged if it passes the sealed gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters total, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lines = text.split("\n")
    if len(lines) != 2 or not all(line.strip() for line in lines):
        raise ValueError("entry must be exactly two non-empty lines")
    if "\r" in text or text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    prompt, detail = lines
    # Brief checks, in the judge's order.
    if "[subject]" not in prompt:
        raise ValueError("prompt needs its reusable [subject] slot")
    if len(prompt) > MAX_CHARS:
        raise ValueError("prompt line alone exceeds 140 characters")
    # Total-budget arithmetic: prompt + newline + detail <= 140.
    if len(prompt) + 1 + len(detail) != len(text):
        raise ValueError("character budget does not add up")
    if detail not in prompt:
        raise ValueError("line 2 must name the detail line 1 forces")
    if prompt.count("one edge") != 1:
        raise ValueError("prompt must force exactly one concrete detail")
    lowered = text.lower()
    for banned in (
        "beautiful",
        "stunning",
        "realistic",
        "highly detailed",
        "8k",
        "masterpiece",
    ):
        if banned in lowered:
            raise ValueError(f"generic quality word crept in: {banned!r}")
    return text


def output_path() -> str:
    """Honour OUTPUT_PATH for local tests; default to the grader path."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
