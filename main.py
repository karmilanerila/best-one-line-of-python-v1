"""Best One Line of Python - entry program.

Writes one line of Python to the output directory (MAKEFUN_OUTPUT_DIR,
default /output) as entry.txt. The line itself is the entry: it turns a
flat list of alternating keys and values into a dict with a single
shared iterator.

The trick: [iter(xs)] * 2 does not make two iterators. It makes a list
holding TWO references to the SAME iterator, so zip() pulls the key and
then the value that follows it, pair after pair, in one pass.

The entry is exactly these 64 characters, no trailing newline, so the
file is byte-for-byte the line the judge reads. The program is fully
deterministic: it writes the same static bytes on every run.
"""

import os

LINE = "print(dict(zip(*[iter('name Ada age 36 city Oslo'.split())]*2)))"

OUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    # Write directly with open("wb") + chmod 0644: no tempfile, so the
    # grader (running as another user) can always read the output.
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
