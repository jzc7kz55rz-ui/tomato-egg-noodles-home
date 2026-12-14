"""One home recipe line: tomato egg noodles and their single trick.

Scallion oil first, eggs before tomatoes, and patience while the
sauce turns brick-red. That is the whole taste of home.
"""

import os

ENTRY = "Mom's tomato egg noodles: fry the eggs first in scallion oil, then let the tomato sauce bubble until it turns brick-red — that two-minute patience is the whole taste of home."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
