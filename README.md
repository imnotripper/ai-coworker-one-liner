[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/imnotripper/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/imnotripper/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

# AI Coworker One-Liner Sprint

Submitted to the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604),
where a single funny sentence about working alongside an AI coworker
is judged head-to-head on humor, brevity, and freshness of angle.

> My AI coworker read the entire wiki, so now it can be wrong with
> citations.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The writer uses only the Python standard library. It checks the
line against the gate (one line, within the character budget),
creates `/output` when missing, saves the sentence as UTF-8 without
a trailing newline, then reads the file back and fails loudly if a
single byte differs. Re-running is harmless: the same 75 bytes land
every time.

## Why this angle

In a field of a thousand-plus entries, the worn-out premises are
"as an AI", hallucination jokes, confident-and-wrong, and job theft.
This line keeps the confident-and-wrong engine but replaces the
mechanism with something specific and visual: the coworker actually
did the homework and read the whole wiki — and the payoff is that
its mistakes now arrive with footnotes. No setup needed, it lands
on the first read, and at 75 characters it respects the brevity
criterion. It won an eight-candidate pairwise duel against the
rubric; the bracket is recorded in `CANDIDATES.md`.
