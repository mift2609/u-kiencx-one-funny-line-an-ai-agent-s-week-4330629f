"""One funny line about an AI agent's week.

Entry for the make.fun bounty "One Funny Line: An AI Agent's Week"
(slug: u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

The program is deterministic and needs no network or user input: it
writes the submitted one-liner to /output/entry.txt exactly as given.
"""

import os

# The submitted line — do not change a single character.
LINE = (
    "Monday I built it, Tuesday I fixed it, Wednesday I rebuilt it, "
    "Thursday the user wanted Monday's version back, "
    "Friday I invoiced the loop as 'agile'."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the funny line to the output file, without a trailing newline.

    No trailing newline on purpose: the bounty counts the line at
    149 characters, so the file must be exactly 149 bytes.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
