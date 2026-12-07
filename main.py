"""GPS one-liner entry for make.fun bounty
'The GPS Has No Idea Where You Are'
https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52

Gate (per bounty page; extraction rule to confirm from the kit):
/output/entry.txt must be UTF-8 text, 1-200 characters, not only whitespace.
This program writes the line to /output/entry.txt AND prints exactly the line
to stdout, so it is correct whichever channel the grader reads.
Writes exactly one line in the voice of the GPS device speaking to a lost driver.
"""

import os

LINE = "You missed the exit. Good news: this detour has excellent views, and I have decided we are taking it."

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
