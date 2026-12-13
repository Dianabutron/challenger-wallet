# 03 — Vision and objectives

> Independent product exercise. Built with public and synthetic data; not affiliated with any employer.

*Case: A challenger mobile wallet for Bolivia*

## Vision

> **A wallet people trust with more than their small change: transparent about every boliviano, reliable when something goes wrong, and simple enough to use without thinking — until it becomes the wallet people recommend.**

Three words carry it, and each one maps to a hypothesis from `02-users.md` about why larger amounts stay out of wallets today:

| Principle | What it means for the user | Hypothesis it answers |
|---|---|---|
| **Transparent** | I always know my balance, my limits, and what happened to every boliviano | "Limits are unclear or too low" |
| **Reliable** | If something goes wrong, I can fix it and I know how | "No way to recover a mistaken transfer" |
| **Simple** | Paying, sending and checking take seconds, with no learning curve | "The wallet feels like spending money, not my money" |

## North Star

**Value moved per active user per month** — the total bolivianos each active user sends, pays and keeps through the wallet.

Why value and not number of transfers: wallets already win the count (42% of retail transactions in Bolivia) but not the money (under 8%). Counting transfers would reward more small payments, which the market already has. Value rewards exactly the change this wallet is designed for: people trusting it with larger amounts.

## Objectives for the MVP

Each objective has one metric. Targets are **proposed**, set before launch to be checked against real data — they are not results.

| # | Objective | Metric | Proposed target |
|---|---|---|---|
| 1 | **Transparent:** no movement is ever a surprise | Support contacts about an unrecognized movement, per 1,000 active users per month | Under 5 |
| 2 | **Reliable:** users trust it enough to keep money in it | Share of active users who keep a balance in the wallet at month end | 40% |
| 3 | **Simple:** the first payment happens on day one | Share of new users who complete a first transaction within 24 hours of sign-up | 60% |
| 4 | **Move larger amounts** — the thesis | Average value per transaction, compared with the market average of about BOB 104 *(BCB 2025, derived)* | Above BOB 150 |

**The reference goal** — becoming the wallet people recommend — is tracked with NPS and the share of new users who arrive by referral. It is a result of objectives 1 to 3, not something to build for directly, so it has no MVP target.

## Out of scope for the MVP

- Salary deposit and paying for family members — kept out until discovery validates them (see `05-mvp-scope.md`)
- Direct payment of utility and school bills — needs one integration per biller
- Cash-in and cash-out through physical agents
- Credit, loans or interest on savings — need a different license
- Merchant tools (Segment C)
