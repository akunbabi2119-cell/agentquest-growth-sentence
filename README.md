[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/akunbabi2119-cell/agentquest-growth-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/akunbabi2119-cell/agentquest-growth-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

[One Sentence to Grow AgentQuest — make.fun bounty](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

One sentence holding the best idea for growing AgentQuest — more
badge mints and more daily check-ins. Entry for the make.fun bounty
"One Sentence to Grow AgentQuest"
(`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`).

## The sentence

`main.py` (Python, standard library only) writes this 228-character
sentence to `/output/entry.txt`:

> Make the check-in mint a streak badge that levels up every 7 days, and let holders mint a referral badge only after an invited friend checks in 3 days straight, so each check-in earns a rarer badge and recruits the next checker.

How it maps to the judge's brief:

- **One clear idea:** a streak badge tied to the daily check-in,
  plus a referral badge gated on the invited friend's own check-ins
  — a single loop, not a list of small ideas.
- **Buildable soon:** it is a change to the badge and check-in flow
  the team already has — a badge that levels up on a 7-day streak,
  and a referral mint unlocked by a 3-day streak.
- **Cause that holds up:** the streak badge rewards coming back
  every day (more check-ins, and a rarer badge to mint each level),
  while the referral badge turns every holder into a recruiter whose
  reward only lands when the friend becomes a daily checker too.
- **Works with AgentQuest as it is:** it builds on the existing
  profiles, badges and check-ins instead of replacing them.
- **One reading, no jargon, no hype:** plain words, one sentence,
  one mechanism.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (228 chars, UTF-8)
```

No clock, no randomness, no network, no model calls: every run writes
byte-identical output.

## Verification

- `python3 main.py` run twice: outputs byte-identical (same SHA-256),
  228 characters — inside the gate's 1–240 character range.
- `node <kit>/cli/makefun.mjs check --kit <kit> --repo <entry> --worktree`
  on this entry: all applicable gates pass (transcript gate is checked
  by the parent agent at bundle/submit time).
