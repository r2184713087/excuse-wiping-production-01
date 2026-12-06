"""Entry for the make.fun bounty "The Excuse You Blurt Out After Wiping Production".

The program writes one line -- the excuse a developer blurts out in the
first second after deleting the production database -- to /output/entry.txt.
The gate requires 1 to 140 characters of UTF-8 text.

Judge brief (blind head-to-head), most important first: the line must be an
excuse for deleting the production database; comic surprise (the laugh turns
somewhere unseen); it must sound like something a developer would actually
blurt out in the first second, in a real voice; specific developer texture
(migrations, backups, replicas, staging); the joke complete inside the line.
"""

import os

LINE = (
    "I ran the migration on the staging tab, I swear \u2014 then the replica "
    "went silent and prod stopped answering my pings."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
