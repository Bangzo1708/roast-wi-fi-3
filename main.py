"""One Line, No Mercy: Roast Your Wi-Fi -- ronde 3 (replacement entry).

Writes a single roast line to /output/entry.txt.

Deterministic, stdlib only, no network, runs in well under 60 seconds.
The output directory is taken from OUTPUT_DIR when set (local testing),
otherwise /output (the grader sandbox). This program never creates,
removes, chmods or otherwise touches the /output directory itself --
it only writes the file inside it.
"""

import os

# Final line, chosen from 3 candidates (see NOTES.md for the full
# comparison). 145 characters, 147 bytes -- inside the 1-180 gate and
# inside the winner playbook's 120-160 byte band.
ENTRY = (
    "My router drops me 12 times a day, then blinks green like "
    "nothing happened \u2014 it's not a connection, it's a gaslighting "
    "boyfriend with an antenna."
)


def main() -> None:
    # Self-check against the competition gate: 1-180 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise ValueError(
            f"ENTRY fails gate: {len(ENTRY)} chars, strip-empty={not ENTRY.strip()}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, "
          f"{len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
