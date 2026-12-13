# 02 — Users: who the wallet is for

> Independent product exercise. Built with public and synthetic data; not affiliated with any employer.

*Case: A challenger mobile wallet for Bolivia*

**Status: hypotheses.** These segments come from the market data in `01-market.md`, not from research. Each one ends with how to test it. None should be presented as a finding until it is validated.

**Decision: the MVP serves Segments A and B.** Segment C was considered and left for a later release (see the end of this file).

The design question they answer:

> How might a new mobile wallet become the place people keep and move larger amounts — salary and household bills — without losing the speed that won the small payments?

So each segment is defined by one thing: **the larger money movement they make today outside the wallet, and why.**

---

## Segment A — The everyday QR user

**Who:** Urban, 18–34, already pays with QR several times a week. Has a bank account and a wallet, often from the same bank.

**Job to be done:** *When I get paid, I want my money where I spend it, so I don't have to think about moving it around.*

**Today:** Salary lands in a bank account. Small amounts are moved to the wallet, or paid by QR straight from the bank app. Savings, rent and larger transfers stay in the bank.

**Why larger amounts stay out of the wallet (hypotheses):**
- Wallet feels like "spending money," not "my money"
- Unclear limits, or limits too low for rent
- No visible protection or way to recover a mistaken transfer

**What would change it:** Salary deposit straight into the wallet; savings pockets separated from spending money; visible limits and a clear dispute flow.

**To validate:** Ask 5 users where their salary lands and what they do with it in the first 48 hours. Look for the moment money moves from bank to wallet and why.

---

## Segment B — The household bill manager

**Who:** 30–55, manages payments for a household: utilities, phone and internet, school fees, family transfers. Often pays for more than one person.

**Job to be done:** *When bills come due, I want to pay all of them in one place and know nothing was missed.*

**Today:** Pays across several channels — bank app, cash at agencies, the provider's own app. Keeps track in their head or on paper.

**Why larger amounts stay out of the wallet (hypotheses):**
- Not all billers are available in one wallet
- No schedule or reminder of what is due
- Paying for others (parents, children) is not designed for

**What would change it:** All recurring bills in one place, with reminders and a history; payment on behalf of other household members.

**To validate:** Ask 5 household managers to list every bill they paid last month and where they paid each one. Count channels.

---

## Segment C — The micro-merchant *(out of MVP scope)*

**Who:** Small seller — corner store, market stall, food vendor, delivery worker. Receives many QR payments a day, mostly small.

**Job to be done:** *When I sell, I want the money to be ready to pay my suppliers, without going to the bank.*

**Today:** Receives QR into a wallet or account, then withdraws cash or transfers to a bank to pay suppliers, often in cash. Money sits in the wallet only between a sale and a withdrawal.

**Why larger amounts stay out of the wallet (hypotheses):**
- Suppliers want cash or bank transfers
- No clear view of daily takings versus what is available
- Fear of holding all the business's money in a phone app

**What would change it:** Supplier payments from the wallet; a daily summary of takings; a separate business balance.

**To validate:** Ask 3 merchants to walk through yesterday's money: what came in, through which channel, and where it went next.

---

## Why A and B, and not C

| | A — QR user | B — Bill manager | C — Micro-merchant |
|---|---|---|---|
| Larger movement today | Salary, rent, savings | Monthly bills, family transfers | Supplier payments, takings |
| Where it happens today | Bank | Several channels | Cash and bank |
| Size | Largest | Large | Large, fragmented |
| What the wallet must build | Salary deposit, savings, trust signals | Biller network, reminders, pay-for-others | Merchant tools, supplier network, business balance |
| In MVP | Yes | Yes | No |

**A and B together** because they are often the same person at different moments: the salary that lands (A) is the money that pays the household bills (B). Serving both closes the loop — money comes in and goes out without leaving the wallet. Serving only one leaves the other half of the loop in the bank.

**C is left out** because it needs a different product — merchant tools and a supplier network — that does not reuse what A and B require. It is a candidate for a later release once the wallet holds balances.

**What this decision costs:** two segments mean more operations competing for the MVP. The scoring in `04-prioritization.md` has to show which A and B operations matter most, not just list everything both segments would want.
