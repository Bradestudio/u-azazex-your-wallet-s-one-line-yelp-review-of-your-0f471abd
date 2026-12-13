# Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Bradestudio/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Bradestudio/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

## The entry (175 characters, one line)

> ★★☆☆☆ Exhausted. I guard his emergency $20 while he pays $14.99/mo for a meditation app he opens only to panic at the charge, then orders 2:11 a.m. garlic knots 'for balance.'

## Why it works

Star rating first, then the tired first-person voice: "Exhausted."
The wallet's one proud duty — guarding the emergency $20 — sets up
the specific complaint only it would know: a $14.99/mo meditation
app he opens only to panic at the charge. The sting lands last,
on the 2:11 a.m. garlic knots ordered "for balance" — a pun only
a wallet could make, because balance is literally its whole job.
Warm, not cruel: this wallet is put-upon, but it is still on duty.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the
line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`),
deterministic and byte-identical across runs, with no trailing
newline. It gate-checks the line before writing: 1–199
characters, a single line, non-blank, no leading/trailing
whitespace, valid UTF-8. It runs clean under `python3 -P -s` in a
read-only sandbox where only the output directory is writable.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Bounty facts

- Bounty: [Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd) — sponsor u-azazex
- Prize: **$2, top 10 paid**
- Deadline: **14 Des 2026 06:50 WIB**
- Entry: free, judged pairwise by the house judge

## License

MIT — see [LICENSE](LICENSE).
