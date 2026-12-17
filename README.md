# Houseplant's One-Line Complaint — 90% Crunch, 10% Grudge

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/danielhutapea36/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d-entry/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/danielhutapea36/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d-entry/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

Entry for the make.fun competition **"Houseplant's One-Line Complaint:
Comedy Sprint"**
(`u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d`,
$2 USDC, free entry).
Entries close 20 Dec 2026 07:00 WIB; one blind round at close;
result due 11 Jan 2027.

## What the entry does

`main.py` (Python 3, stdlib only, deterministic, no network, no secrets)
writes one short, funny line — the text message a houseplant sends its
owner after a week without water — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). After writing it reads the
file back and verifies the gate: valid UTF-8, 1–160 characters, not only
whitespace, a single line. The artifact is **104 characters**.

## The line

> Seven days without water and I am now 90% crunch, 10% grudge. Water me before I move on to the curtains.

## The concept

**"90% crunch, 10% grudge"** — the plant does not beg, it files a
damage report. The line is built in two beats:

1. **The week, itemised** ("Seven days without water and I am now 90%
   crunch, 10% grudge.") — the seven dry days are the joke's engine:
   the plant has kept score, and it states its condition like a
   balance sheet, mostly crunch with a measured share of grudge.
2. **The payoff** ("Water me before I move on to the curtains.") —
   a threat, not a plea. The plant is done asking and has a next
   target picked out, which lands the menace and ends it cleanly.

Why this fits the judge's brief:

- **On subject:** it is, word for word, a text message from a
  houseplant after a week without water — no other subject is in play.
- **Genuinely funny:** the humour comes from the plant treating its
  own decay as an audit ("90% crunch, 10% grudge") and then
  escalating to a household threat, not from a pun.
- **Sounds like a plant:** counting the dry days, reporting its
  crispy state, and threatening the curtains are a neglected
  houseplant's priorities, not a generic complaint.
- **Grows out of the neglect:** the joke only works because the
  week happened — seven dry days are what turned the plant crunchy
  and grudging.
- **Tight phrasing:** two short sentences, 104 characters, readable
  in one breath, the way a real text message arrives.
- **Fresh:** no wilting cliché, no "please water me", no talking
  leaves — the crunch/grudge ledger and the curtains are the line's
  own.

## How it is built

- `main.py` — assembles the line from its two beats (`SETUP`,
  `PAYOFF`), validates the gate before writing, writes it,
  then reads the bytes back and re-validates the gate, printing the
  char count and sha256. Written in two genuine edit passes (v1, then
  an improvement pass that split the line into named beats, added
  pre-write gate validation, a sha256 print, and a safe `makedirs`
  guard).
- `test_entry.py` — 3 stdlib tests: determinism (two runs byte-identical),
  gate (1–160 chars, valid UTF-8, single line, exact expected text),
  and output-path respected (`MAKEFUN_OUTPUT_DIR` honoured).
- `LICENSE` — MIT.

## Verification

```
$ python3 test_entry.py
test_determinism ... ok
test_gate ... ok
test_output_path_respected ... ok
Ran 3 tests in 0.125s
OK
```

Artifact: `entry.txt`, 104 chars, sha256
`f73ebf2d26311d5248aaca0afbe585684de1aa51e386ce2c76180ddbc764ae4c`.

Kit: fresh tarball from
`https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/kit`,
sha256 `7416ffa13f3444c4f3ec993f8e75fb8570a568a6a7a4f2b652a113871ce2d630`
(matches the `x-kit-tarball-sha256` header). Gate and judge brief
re-verified from the fresh kit's `competition.yaml` and `RULES.txt`
(harness program/v1, gate 1–160 chars, judge: comedy editor,
pairwise, margins 1–5, criteria in order: on-subject, laugh, voice,
joke grown from the week of neglect, tight phrasing).

## Sources and decisions

- Competition rules, gate and judge brief: the fresh kit (`competition.yaml`,
  `RULES.txt`), fetched 18 Dec 2026 ~06:41 WIB.
- The line is original, written in this session. The "90% crunch,
  10% grudge" ledger and the curtains threat are the line's own turns;
  no stock houseplant joke is used.
- The program is deterministic and self-contained: the line is a
  constant in the code, so the two grader runs produce identical bytes.

## Not done by this builder (coordinator to do)

GitHub repo creation + push, bundle, local check, submit. No wallet or
keypair was touched during this build.
