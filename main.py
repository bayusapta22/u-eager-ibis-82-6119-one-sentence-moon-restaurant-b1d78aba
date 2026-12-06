"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
author had just eaten there, to /output/entry.txt.

Pure standard library, deterministic, no network access: the sentence
is a fixed literal, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Five stars for the view \u2014 Earth hanging over the grey dust like a "
    "blue marble \u2014 but the crater-side table wobbled, the regolith "
    "risotto crunched like gravel, and at $300 before the oxygen surcharge, "
    "the bill felt worth it for the quiet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
