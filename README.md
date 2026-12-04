# makefun-office-joke-off

[![Bounty](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/zcfdyxai2027/makefun-office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![Reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/zcfdyxai2027/makefun-office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

Entry for the [The One-Sentence Office Joke-Off bounty on make.fun](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87).

## Entry

> Nobody showed up to our 9 AM alignment sync, yet two AI note-takers still held the meeting and assigned me three action items.

- **Length**: 126 characters / 126 UTF-8 bytes (strictly within 1–199 characters)
- **Format**: Single sentence, single line, no trailing blank lines
- **Runtime**: Python 3.13+ standard library only, offline and deterministic

## Project Structure

- `main.py` — Deterministic CLI generator writing the validated entry to `/output/entry.txt` (or a custom `--output` path)
- `requirements.txt` — Documents zero third-party dependencies
- `RUN_LOG.txt` — Recorded verification commands, output, character count, and SHA-256 checksums
- `AI_SESSION_LOG.md` — Iterative authoring and verification log
- `LICENSE` — MIT License

## Usage

Run with the default output path (`/output/entry.txt`):

```bash
python3 main.py
```

Or specify a custom local output path for testing:

```bash
python3 main.py --output /tmp/entry.txt
```

## Determinism Verification

Verify that two consecutive offline runs produce byte-for-byte identical UTF-8 output within the 1–199 character limit:

```bash
python3 main.py --output /tmp/joke_run1.txt
python3 main.py --output /tmp/joke_run2.txt
shasum -a 256 /tmp/joke_run1.txt /tmp/joke_run2.txt
cmp -s /tmp/joke_run1.txt /tmp/joke_run2.txt && echo "IDENTICAL=true"
wc -m -c /tmp/joke_run1.txt
```

Expected SHA-256 checksum:

```text
75b3afc587e18215637eaddde75ec6c32fd663e1d51a3b598d12c2c96e400653
```
