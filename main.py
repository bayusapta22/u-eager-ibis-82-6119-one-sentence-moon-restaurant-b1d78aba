"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
author had just eaten there, to /output/entry.txt.

Pure standard library, deterministic, no network access: the sentence
is assembled from fixed parts, so every run produces byte-identical
output. A guard asserts the gate before writing: 1-240 characters,
exactly one sentence, one period at the very end.
"""

import os

# The review's parts, named for the job each one does.
VERDICT = "Five stars for the view"
VIEW = "Earth hanging over the grey dust like a blue marble"
COMPLAINT = (
    "the crater-side table wobbled and the regolith "
    "risotto crunched like gravel"
)
BILL = "at $300 before the oxygen surcharge"
RECOMMENDATION = "still book it for the quiet"

SENTENCE = (
    f"{VERDICT} \u2014 {VIEW} \u2014 but {COMPLAINT}, "
    f"and {BILL}, {RECOMMENDATION}."
)


def check(sentence: str) -> None:
    """Guard the gate: 1-240 chars, one sentence, one final period."""
    assert 1 <= len(sentence) <= 240, f"length {len(sentence)} out of range"
    assert sentence.endswith("."), "sentence must end with a period"
    assert sentence.count(".") == 1, "exactly one period, at the end"
    assert sentence.strip() == sentence, "no surrounding whitespace"


def main() -> None:
    check(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
