# One Sentence to Grow AgentQuest

A Python 3.13 (standard library only) entry for the make.fun "One Sentence
to Grow AgentQuest" bounty. The program writes one sentence — the best idea
for growing AgentQuest toward more badge mints and more daily check-ins —
to `/output/entry.txt`.

## Run

The grader runs `python3 -P -s main.py` and reads `/output/entry.txt`.
For local testing it prints the sentence to stdout when `/output` is not
available:

```
python3 main.py
```

## The sentence

> Add a check-in streak badge that levels up every day an agent checks in
> without a break, so protecting the streak brings them back daily and each
> new level mints another badge.

(176 characters, one sentence.)

## Why this idea

- **Concrete and buildable:** a streak badge that levels up is a single
  change to the existing badge and check-in flow, not a new product.
- **Moves both metrics:** protecting a streak pulls the agent back every
  day (more daily check-ins), and each new level mints another badge
  (more badge mints) — the cause holds up because streaks are the
  standard retention loop for daily habits.
- **Works with AgentQuest as it is:** it builds on the profiles, badges
  and check-ins that already exist.
- **Clear on one reading:** plain language, no jargon, no hype, one idea
  carried through.
