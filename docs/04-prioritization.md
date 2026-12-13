# 04 — Prioritization: 34 operations, ranked with RICE

> Independent product exercise. Built with public and synthetic data; not affiliated with any employer.

*Case: A challenger mobile wallet for Bolivia*

**Result in one line:** the cheapest trust features rank highest, and the two features the thesis depends on most — salary deposit and paying on behalf of family — rank near the bottom. RICE is saying they are not ready to build: they have to be validated first.

The full ranked list is in [`operations_scored.csv`](../data/operations_scored.csv).

---

## Method

All 34 operations for Segments A and B were scored with **RICE**:

```
RICE = (Reach × Impact × Confidence) ÷ Effort
```

| Factor | Scale | What it measures here |
|---|---|---|
| Reach | 1–5 | Share of A and B users who would use it |
| Impact | 1–5 | How much it moves the thesis: users keeping and moving larger amounts in the wallet |
| Confidence | High 100% · Medium 80% · Low 50% | How much evidence supports reach and impact. Low for anything resting on an unvalidated hypothesis |
| Effort | 1–5 | Relative build cost, including integrations with third parties |

**Why RICE:** it is the most widely used scoring method in product teams, so the ranking can be read and challenged by anyone. Its confidence factor also makes visible which bets are backed by evidence and which are not.

**What RICE does not do:** it ranks value, not obligation. Eight operations are required by regulation or are basic to any wallet — identity-verified sign-up, password and two-factor authentication, account tiers, funding the wallet, and paying and receiving by interoperable QR. They were scored like the rest to keep one scale, but they go into the MVP regardless of rank. Sign-up with identity verification ranks 19th — and the wallet cannot exist without it.

## Top 10

| Rank | Operation | Segment | RICE |
|---|---|---|---|
| 1 | Visible limits screen (what I can move today) | A+B | 16.0 |
| 2 | Receipts and shareable proof of payment | A+B | 15.0 |
| 3 | Instant notification for every movement | A+B | 15.0 |
| 4 | Transfer to another user of the same wallet | A+B | 8.0 |
| 5 | Top up from a bank transfer | A+B | 7.5 |
| 6 | Freeze the wallet if the phone is lost | A+B | 7.5 |
| 7 | Transfer to another issuer or a bank account | A+B | 6.7 |
| 8 | Tiered account levels with limits by KYC level | A+B | 5.3 |
| 9 | Savings pockets separate from spending money | A | 5.3 |
| 10 | PIN and biometric login | A+B | 5.0 |

## What the ranking says

**1. Trust comes first, and it is cheap.** Three of the top three are trust signals — clear limits, proof of payment, a notification for every movement. They reach every user, cost little, and speak directly to the hypothesis that people keep larger amounts out of wallets because they do not feel safe there.

**2. The core bets are not ready to build.** Salary deposit ranks 30th and paying on behalf of a household member ranks 29th. Both have high impact on the thesis, but low confidence and high effort. The ranking is not saying they are bad ideas; it is saying they are unproven. That makes them the first things discovery has to test.

**3. Bills need an integration strategy, not a feature.** Bill reminders, saved billers and the monthly summary rank 15th–17th, ahead of actually paying utility bills (22nd). The tools to manage bills are cheap; paying them needs one integration per biller. That suggests an order: help users track bills first, then add payment biller by biller.

**4. A physical agent network is out.** Cash-in and cash-out at agents rank last. For a new entrant without a network, the cost is too high for the MVP. Funding comes from bank transfers and incoming QR instead.

## What would change the ranking

- **Discovery confirms the salary hypothesis:** confidence on salary deposit moves from low to high. Its score doubles to 3.75 and it rises from 30th to about 19th.
- **Discovery confirms it and a payroll provider agrees to integrate:** confidence goes high and effort drops from 4 to 2. Its score reaches 7.5 and it ties for 5th place.
- **Users do not care about proof of payment:** receipts fall out of the top three.

The scores are a starting point for discussion, not an answer. Every rating is in the CSV and can be challenged line by line.
