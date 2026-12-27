"""One sentence: the excuse an umbrella gives for folding.

Entry: 153 chars / 153 bytes, cap 200 characters, one sentence.
Single mechanism: after 100 drizzles of service, Dana used the
umbrella as a shield against a bus splash at 8:10, so the revenge
is already completed and her 9am interview suit takes the puddle.
"""

import os

ENTRY = (
    "I survived 100 drizzles, Dana, but at 8:10 you used me as a "
    "shield against the bus splash, so I folded and your 9am "
    "interview suit took the whole puddle."
)
CAP = 200


def write_entry(output_dir, name, text):
    path = os.path.join(output_dir, name)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass
    return path


def main():
    assert len(ENTRY) == 153, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 153
    assert len(ENTRY) <= CAP
    assert "\n" not in ENTRY
    # Exactly one sentence: a single terminal period.
    assert ENTRY.count(".") == 1
    assert ENTRY.startswith("I survived 100 drizzles, Dana,")
    assert ENTRY.endswith("took the whole puddle.")
    # Excuse, not threat: the folding and the damage are already
    # done, pinned to the 8:10 splash and the 9am interview.
    assert "I folded" in ENTRY and "I'll" not in ENTRY
    assert "8:10" in ENTRY and "9am interview suit" in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_entry(output_dir, "entry.txt", ENTRY)
    write_entry(output_dir, "entry", ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
