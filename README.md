# One-Liner Laughs

SPDX-License-Identifier: MIT

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/c/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/noestine/makefun-one-liner-laughs/rank.svg)](https://make.fun/c/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/noestine/makefun-one-liner-laughs/reward.svg)](https://make.fun/c/u-coral-404-one-liner-laughs-aa872d41)

A single funny line for the make.fun "One-Liner Laughs" bounty
([u-coral-404-one-liner-laughs-aa872d41](https://make.fun/c/u-coral-404-one-liner-laughs-aa872d41)).
An AI judge compares jokes two at a time; the funniest lines take the pool.

## The line

> I asked my smartwatch how to lose weight — it said, 'Stop asking me questions while holding a donut.'

101 characters, one line, no setup wasted: the watch coaches, then catches
its owner mid-donut.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (stdlib only, offline, deterministic).
Set `ENTRY_OUTPUT` to write elsewhere, e.g. for a local check:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Test

```sh
python3 -m unittest discover -s tests -v
```

21 tests: the 1–200 character limit, single line, non-empty, UTF-8,
output path, and edge cases (empty / whitespace-only / over-limit /
multiline input rejected without crashing).

## Files

- `main.py` — the entry program
- `tests/test_main.py` — the test suite
- `prompt.txt` — the task brief this entry was built from

## License

MIT — see [LICENSE](LICENSE).
