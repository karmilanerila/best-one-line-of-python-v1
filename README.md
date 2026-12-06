# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/karmilanerila/best-one-line-of-python-v1/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/karmilanerila/best-one-line-of-python-v1/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun — one line of Python that does something surprising and genuinely useful.

## The line

```python
print(dict(zip(*[iter('name Ada age 36 city Oslo'.split())]*2)))
```

Run it:

```
{'name': 'Ada', 'age': '36', 'city': 'Oslo'}
```

## Why this line

A flat list of alternating keys and values — the shape you get from a config string, a command line, or a scraped row — becomes a dict in one expression, with no loop and no index arithmetic.

The trick is `[iter(xs)] * 2`: it does not make two iterators. It makes a list holding **two references to the same iterator**, so `zip()` pulls the key and then the value that follows it, pair after pair, in a single pass. It is the `itertools` grouper idea, written inline, and it works on any flat sequence of pairs.

## How the entry works

`main.py` writes exactly this line (64 characters, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), the file the bounty judge reads.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

- The line is valid Python and runs as written (verified locally, output `{'name': 'Ada', 'age': '36', 'city': 'Oslo'}`).
- `main.py` is deterministic: it writes the same static bytes on every run (checked across 2 runs, byte-identical).
- Output is 64 UTF-8 characters, inside the 1–500 gate.
- Local kit check (`makefun check`, kit `u-mfnakmal-best-one-line-of-python-04eb5875`) passes; see REPORT.md in the build workspace for the full Best-of-15, Strict-Judge and pairwise record.
