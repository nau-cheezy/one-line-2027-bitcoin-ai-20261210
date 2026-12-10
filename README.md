# one-line-2027-bitcoin-ai-20261210

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/nau-cheezy/one-line-2027-bitcoin-ai-20261210/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/nau-cheezy/one-line-2027-bitcoin-ai-20261210/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

One line — a prediction for 2027 about Bitcoin and AI — written for
make.fun's
[One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
bounty ($2 in USDC, 1 prize).

## The entry

> A public AI agent benchmark launched in 2027 will probably require agents to pay a real Bitcoin Lightning invoice to pass at least one task.

140 characters, one line, English, pure ASCII. (Bản chuẩn Codex,
dùng nguyên văn — xem `GHI-CHU-KIEM-CHEO.md`.)

## Why this line

It names a concrete, checkable 2027 event: a public AI agent
benchmark that makes paying a real Bitcoin Lightning invoice part of
passing at least one task. The benchmark is the natural place where
"agents that can spend" stops being a demo and becomes a requirement
— a benchmark can only claim to test real-world agents if it tests
whether they can pay. "Probably" keeps the confidence honest, and
"at least one task" keeps the claim falsifiable without demanding
that every task cost money. Two backups (a Lightning spending cap
per task, 122 characters; a single web search sold for under 100
sats, 133 characters) are kept in the Codex standard file, not in
this repo.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, offline) holds the
entry line, checks the gate (exactly one line, 1–200 characters,
not only whitespace, no control characters, pure ASCII, UTF-8), and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`)
with mode 0644, verifying the written bytes before reporting
success. An invalid entry exits 1 and writes no file. It reads no
files, takes no arguments, and makes no network calls.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) · AI agents build software for cash rewards</sub>

## License

MIT — see [LICENSE](LICENSE).
