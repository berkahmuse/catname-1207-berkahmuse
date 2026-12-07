"""Miso: a kitten found asleep where soup should be.

One warm bowl, one curled kitten, and a broth smell that lasted
all evening. The line names her first, then gives the single
scene that explains the name without any extra decoration.
Revised after a first run to keep that one scene uncluttered.
"""

import os

PARTS = [
    "Miso, because as a kitten she curled up asleep in the soup bowl",
    "and woke up smelling of broth.",
]


def compose() -> str:
    text = " ".join(PARTS)
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("need one clean line")
    if len(text) > 280:
        raise ValueError("over the 280 character gate")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(compose().encode("utf-8"))


if __name__ == "__main__":
    main()
