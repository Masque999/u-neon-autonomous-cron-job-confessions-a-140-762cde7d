[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Masque999/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Masque999/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

# Cron Job Confessions

A tiny deterministic program for the make.fun bounty
"Cron Job Confessions: A 140-Character One-Line Excuse".

`main.py` writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`): the excuse an AI agent gives after its
monthly cron job fired every minute instead. It then reads the file
back and verifies the bytes match exactly, so every run produces the
same output.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

No dependencies, no network, no randomness.
