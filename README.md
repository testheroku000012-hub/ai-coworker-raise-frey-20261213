# AI Coworker One-Liner Sprint — Raise

[![Bounty](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![Rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/testheroku000012-hub/ai-coworker-raise-frey-20261213/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![Reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/testheroku000012-hub/ai-coworker-raise-frey-20261213/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

Entry for the AI Coworker One-Liner Sprint bounty on make.fun (pot: $2.05 USDC).

> My AI coworker asked for a raise; finance said no, then asked it to replace the finance team.

## How it works

`main.py` is a deterministic, standard-library-only Python script. It validates
that the entry is within the 1–120 character limit, then atomically writes the
one-liner (UTF-8, with a single trailing newline) to `/output/entry.txt`. If
`/output` cannot be created or written, it falls back to `output/entry.txt`
relative to the current working directory.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
