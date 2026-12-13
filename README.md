[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/imnotripper/ai-coworker-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/imnotripper/ai-coworker-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

# AI Coworker One-Liner Sprint

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604):
one funny line about working with an AI coworker, judged pairwise on
humor, brevity and freshness.

> My AI coworker read the entire wiki, so now it can be wrong with
> citations.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` has zero dependencies (standard library only); it creates
`/output` if needed, writes the line to `/output/entry.txt` as UTF-8
with no trailing newline, reads it back byte-for-byte, and exits
non-zero if the line ever breaks the one-line / length gate. Safe to
re-run: every invocation rewrites the identical 75-byte file.

## Design note

With over a thousand entries in the field, the crowded angles are
"as an AI", hallucination, confident-and-wrong, and taking your job.
This entry keeps the confident-and-wrong core but changes the
mechanism: the coworker genuinely did the homework — read the entire
wiki — and the reward is that its mistakes now arrive with footnotes.
Specific, visual, and it lands on first read with no setup. Eight
candidates were dueled pairwise against the rubric; see
`CANDIDATES.md`. The line is 75 characters, one line.
