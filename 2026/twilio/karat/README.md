# Twilio Karat Round I practice

Ten 20-minute, Python 3.9+ work samples based on the recruiter brief and the ranked practice list. The exercises use original starter code and follow-ups modeled on the expected round. The exact live questions, timing per follow-up, language, and editor are unverified.

## Start here

From this directory, run these commands. The first new attempt for problem 01 is `01-001`. Use the actual ID printed by the launcher.

```bash
python3 practice.py list
python3 practice.py new 01 --label cold
python3 practice.py status 01-001
python3 practice.py check 01-001
python3 practice.py next 01-001
python3 practice.py check 01-001
python3 practice.py next 01-001
python3 practice.py finish 01-001
```

Open **only** `attempts/01-001/` in your editor or assistant. Read `PART_1.md`, run `python3 app.py sample.json` inside that directory, and work from `app.py` into `service.py` and `models.py`. The app runs on its supplied smoke input. The starter intentionally fails some interview checks. Each revealed part brings its own tests. Later parts are additive, so earlier tests remain active.

- **0–5 minutes** — Read Part 1. Clarify the input and output. Find the entry point and baseline behavior. Make the first contract pass.
- **5–13 minutes** — Reveal Part 2 with `next`. Implement the central logic and run the cumulative checks.
- **13–20 minutes** — Reveal Part 3 with `next`. Handle the extension without breaking earlier callers. Explain one invariant, the complexity, and a test that would catch a plausible bug.
- **At 20 minutes** — Run `finish`. It freezes the elapsed time, runs every revealed check, and leaves a `REVIEW.md` in that attempt. Failing checks are normal in an incomplete attempt.

The timer is advisory. Use `status` to see it, `show` to reread the current brief, and `next` to reveal a follow-up whenever you are ready. Run `python3 -B -m unittest discover -s tests -v` from inside an attempt if you prefer to stay in the editor's terminal.

## Repeat without resetting anything

```bash
python3 practice.py new 01 --label "second attempt with AI"
python3 practice.py new 02 --label cold
python3 practice.py history
python3 practice.py history 01
```

Every `new` copies the clean starter into its own directory and starts a fresh clock. The prompts and tests are fixed for repeatable comparisons. Earlier code, revealed prompts, elapsed times, and notes stay in place. Attempt directories are ignored by Git by default.

For a paired mock, have the interviewer control when to run `next`. For solo AI practice, ask the assistant to trace the current code path or review a small patch against one boundary case. Read the proposed diff, run the tests, and explain the change yourself. Open only the current attempt so your assistant sees the same materials you do. Use the live assessment's own tooling instructions on interview day.

## Exercises

| ID | Work sample |
|---|---|
| 01 | Weighted interval overlap and tier breach ranking |
| 02 | Tiered leaderboard with vote replacement |
| 03 | Reservation assignment to compatible workers |
| 04 | Presence and understaffing from access logs |
| 05 | Progressive usage billing and corrections |
| 06 | Sliding-window webhook quotas |
| 07 | Delayed retry scheduler and priority |
| 08 | Out-of-order delivery event reconciliation |
| 09 | Time-bounded asset grants and deny overrides |
| 10 | Attribution across overlapping campaigns |

Each problem has a starter, three candidate briefs, and cumulative executable checks. The top-level `problems/` directory contains future stages for the launcher and for whoever runs your mock.
