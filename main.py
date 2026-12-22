"""The Strangest Gift Tag Under the Christmas Tree — make.fun entry.

Writes one funny, original fictional Christmas gift tag, 120
characters or fewer, to /output/entry.txt.

Stdlib only. Fully deterministic: the same tag is written every run.
"""

import os

# A gift tag, not just a joke: it names who it is to and from, hints
# at what is inside the ordinary-looking box, and turns a familiar
# Christmas image (a reindeer) into a small revenge story with a
# polite sign-off. The laugh and the unanswered question — what
# happened in '09, and why does he keep the antler? — land together.
TAG = (
    "To: Tom. From: the reindeer you hit in '09. "
    "Inside is my other antler — we're even now. Merry Christmas."
)


def main():
    text = TAG.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
