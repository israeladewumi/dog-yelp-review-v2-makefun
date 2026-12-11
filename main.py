"""A dog's one-line Yelp review of its human household, version 2.

Round 1 history: the first entry (four stars, a 6 a.m. kettle banged
like it owed him money, the radiator end left free, toast corners
dropped) ranked 1,534 of 1,973 at 41.43%, well below the paid top-5
bar. Its neighbours were same-shape lines at the same score, so the
detail did not separate. This challenger keeps the Yelp shape but
sharpens the turn: the rating argues with itself (three stars for a
walk promised at six and delivered at six forty), the exact detail
is the lead found in his own coat pocket, and the closer lands as a
verdict on the human's breed rather than a summary of the complaint.

The finished line is written to /output/entry.txt for the kit
checker, which requires UTF-8 text of 1 to 199 characters.
"""

import os


# --- The review line --------------------------------------------------
# Three stars, withheld for lateness. The joke lands early: six
# promised, six forty delivered, and the missing lead was in his own
# coat pocket the whole time. The dog's evidence is floor-level and
# bodily (waiting by the door with its whole body), and the verdict
# classifies the human the way dogs are classified: punctuality is
# not his breed. At 172 characters the line keeps 27 characters of
# headroom under the 199 cap.
LINE = (
    "3 stars: walk is promised at six, delivered at six forty after "
    "he finds the lead in his own coat pocket, I wait by the door "
    "with my whole body, punctuality is not his breed"
)


def check_line(line):
    """Assert every gate the entry is judged against."""
    # Kit gate: 1 to 199 UTF-8 characters, and not only whitespace.
    assert 1 <= len(line) <= 199, "line must be 1-199 characters"
    assert line.strip(), "line must not be only whitespace"

    # The gated text is pinned at exactly 172 characters.
    assert len(line) == 172, "line length is pinned at 172 characters"

    # One line only: no embedded newline characters.
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must not contain carriage returns"

    # Plain punctuation only: commas carry the turns, no em-dashes.
    assert "—" not in line, "line must not contain an em-dash"

    # Rating shape: a three-star verdict, argued down by lateness.
    assert line.startswith("3 stars:"), "line must open with 3 stars"

    # The household details the joke turns on must all be present.
    required_phrases = (
        "promised at six",
        "six forty",
        "lead in his own coat pocket",
        "with my whole body",
        "punctuality is not his breed",
    )
    for phrase in required_phrases:
        assert phrase in line, f"missing required phrase: {phrase}"

    # Order matters: the broken promise lands before the bodily
    # evidence, and the breed verdict closes the review.
    assert line.index("six forty") < line.index("with my whole body")
    assert line.endswith("punctuality is not his breed")


def main():
    line = LINE
    check_line(line)

    # ENTRY_OUT lets local mock runs write to a temporary path; the
    # grader reads the default /output/entry.txt. The line is written
    # exactly, with no trailing newline, so the bytes the judge reads
    # are the 172 characters pinned above.
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent_dir = os.path.dirname(out_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
