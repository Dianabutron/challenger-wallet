# 05 — MVP scope: 19 operations

> Independent product exercise. Built with public and synthetic data; not affiliated with any employer.

*Case: A challenger mobile wallet for Bolivia*

**Decision:** the MVP is the **top 19 operations by RICE**. That cut includes all 8 operations required by regulation or basic to any wallet, and gives each target segment the core of its job: Segment A can receive, keep and move money; Segment B can track the household's bills.

## How the cut was made

1. **First cut at rank 12.** It contained only shared and Segment A operations. Nothing served Segment B's job — managing the household's bills — even though the MVP targets both segments.
2. **Moved the cut to rank 17.** Ranks 14 to 17 are Segment B's four cheapest operations, each with effort 2 of 5. Including them makes the MVP consistent with the segment decision at low cost.
3. **Checked the must-haves.** The two required operations still below the line ranked 18th and 19th. Including them makes the MVP exactly the top 19, with no exceptions to the ranking.

## In the MVP

| Rank | Operation | Serves | Why it is in |
|---|---|---|---|
| 1 | Visible limits screen | A+B | Highest RICE; answers the "limits too low" hypothesis |
| 2 | Receipts and shareable proof of payment | A+B | Basic to any wallet; trust |
| 3 | Instant notification for every movement | A+B | Ranked; trust. Not required by the BCB — a product choice |
| 4 | Transfer to another user of the same wallet | A+B | Ranked |
| 5 | Top up from a bank transfer | A+B | Basic to any wallet; how it is funded |
| 6 | Freeze the wallet if the phone is lost | A+B | Ranked; security. Not required by the BCB — a product choice |
| 7 | Transfer to another issuer or a bank account | A+B | Ranked; needed to move larger amounts out |
| 8 | Tiered account levels with limits by KYC level | A+B | Likely required by account-tier rules (to verify) |
| 9 | Savings pockets separate from spending money | A | Ranked; core of Segment A's job |
| 10 | PIN and biometric login | A+B | Required: password and two-factor authentication (BCB CIEX 8/2021) |
| 11 | Receive a QR payment from any wallet | A+B | Basic to any wallet; interoperability |
| 12 | Receive a transfer from another issuer or bank | A+B | Ranked |
| 13 | Pay with interoperable QR | A+B | Basic to any wallet; interoperability |
| 14 | Mobile phone top-up | B | Added for Segment B; builds the payment habit |
| 15 | Bill reminders and due dates | B | Added for Segment B |
| 16 | Saved billers and household bill list | B | Added for Segment B |
| 17 | Monthly bill summary and history | B | Added for Segment B |
| 18 | Report a mistaken transfer and track the claim | A+B | Consumer-protection claims channel (to verify with ASFI) |
| 19 | Sign up with ID and selfie (KYC) | A+B | Required: identity-verified account (BCB CIEX 8/2021) |

## Later

| Release | Operations | Gate to build |
|---|---|---|
| **Next** | Pay utility bills · Pay internet and phone bills · Scheduled and recurring payments · Link a bank account · Savings goals | First biller integrations signed; MVP retention data |
| **After discovery** | Salary deposit · Pay a bill on behalf of a household member · Trusted household members list · Pay school fees | The salary and household hypotheses validated in interviews |
| **Not planned** | Request money with a link · Round-up savings · Spending categories · Split a bill · Cash-in and cash-out at agents | Low RICE; agents need a physical network |

## What this MVP does and does not prove

**It tests whether trust moves money.** Every trust feature is in. If users with clear limits, receipts, notifications and a claims channel move more per transaction than the market average of about BOB 104, and keep a balance between transactions, the trust hypothesis holds.

**It does not test the core bets.** Salary deposit and paying for family are out until discovery validates them. The MVP is built to learn whether they are worth building, not to bet on them blind.

**Segment B is served by managing bills, not paying them.** Users can track every bill in one place but pay only top-ups in the wallet; other bills are paid by QR or transfer. Paying each biller directly needs one integration per provider and comes in the next release.

## Size

19 operations with a combined effort of 41 points on the 1–5 scale. 13 of the 19 have effort 1 or 2. Five have effort 3 — transfers out, incoming transfers, account tiers, savings pockets and the claims flow — and the heaviest is KYC sign-up (4).
