# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass. It sets the agent's role,
spells out concrete engineering constraints (strict typing with no escape
hatches, explicit error handling, tests, a clean build and lint gate), tells
the agent how to verify its own work and what proof to show before calling
the app shipped, and stays adaptable across projects through `<...>`
placeholders and `[QUICK]` / `[FULL]` variants.

## How it works

`main.py` (stdlib only) writes the formula from `formula.txt` to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, byte for byte, after self-checking the
competition gate: UTF-8 text of 1–1000 characters, not only whitespace.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
