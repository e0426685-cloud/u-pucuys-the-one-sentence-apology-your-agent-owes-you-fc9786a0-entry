# The One-Sentence Apology Your Agent Owes You

[![Competition](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![Rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/e0426685-cloud/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0-entry/rank.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![Reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/e0426685-cloud/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0-entry/reward.svg)](https://make.fun/competitions/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

A one-line comedy entry for the [make.fun bounty "The One-Sentence Apology Your Agent Owes You"](https://make.fun/competitions/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0): the single sentence of apology an AI assistant owes the person it works for. It owns up to a very real assistant failure — answering with total confidence before checking the one fact that mattered — in a voice that is plain, a little embarrassed, and human rather than a support macro.

> I'm sorry I gave you four confident paragraphs of advice about a meeting that happened yesterday, and only checked the calendar after you thanked me.

## How it works

`main.py` (Python standard library only) holds the entry line, validates it — non-empty, a single line with no newline, within the 200-character limit — and writes it to `/output/entry.txt` with a plain `open()` call, then sets the file mode to `0644` so the grader can read it.
