# 06 — PRD: Challenger mobile wallet, MVP

> Independent product exercise. Built with public and synthetic data; not affiliated with any employer.

| | |
|---|---|
| **Product** | A challenger mobile wallet for Bolivia |
| **Release** | MVP — 19 operations |
| **Status** | Draft for review |
| **Last updated** | December 1, 2026 |
| **Related** | `01-market` · `02-users` · `03-vision` · `04-prioritization` · `05-mvp-scope` |

---

## 1. Problem

Mobile wallets in Bolivia carry **42% of retail transactions but under 8% of their value** (BCB, first half of 2026). People use them for small, frequent payments and keep larger money — salary, rent, household bills — in bank channels.

Four of the five authorized issuers are banks, and their wallets are built as an extension of a bank account. None is designed around how people manage their money from the moment it arrives to the moment it is spent.

**Our hypothesis:** larger amounts stay out of wallets mainly for lack of trust — unclear limits, no way to fix a mistake, and a feeling that the wallet is for spending money, not for keeping it. *This is a hypothesis, to be tested; see section 10.*

## 2. Users

| Segment | Job to be done | In MVP |
|---|---|---|
| **A — Everyday QR user** | When I get paid, I want my money where I spend it, so I don't have to think about moving it around | Yes |
| **B — Household bill manager** | When bills come due, I want to pay all of them in one place and know nothing was missed | Yes — manage bills; pay top-ups |
| C — Micro-merchant | When I sell, I want the money ready to pay my suppliers | No |

## 3. Goals and metrics

**North Star:** value moved per active user per month.

| Principle | Metric | Proposed target |
|---|---|---|
| Transparent | Support contacts about an unrecognized movement, per 1,000 active users per month | Under 5 |
| Reliable | Share of active users with a balance at month end | 40% |
| Simple | Share of new users with a first transaction within 24 hours of sign-up | 60% |
| Larger amounts | Average value per transaction (market: about BOB 104) | Above BOB 150 |

Targets are proposed before launch and will be reset after the first 60 days of real data.

## 4. Scope

**In the MVP:** the top 19 operations by RICE score (see `05-mvp-scope.md`).

**Out of the MVP:** salary deposit, paying on behalf of household members, direct payment of utility and school bills, scheduled payments, agent cash-in and cash-out, credit and interest, merchant tools.

## 5. Functional requirements

Grouped into five epics. Each requirement traces to an operation in `operations.csv`.

### Epic 1 — Account and access

| ID | Requirement | Op |
|---|---|---|
| FR-01 | A user can open an account with a national ID and a selfie. The account is linked to their full name, ID number and mobile number only after identity is verified. | OP01 |
| FR-02 | Each account has a tier set by its level of verification. Each tier has its own transaction and balance limits. | OP02 |
| FR-03 | A user sets a password at sign-up and can enable biometric unlock for opening the app. | OP03 |
| FR-04 | Every payment order and every change to a beneficiary requires a second, single-use authentication factor. | OP03 |

### Epic 2 — Money in

| ID | Requirement | Op |
|---|---|---|
| FR-05 | A user can add money to the wallet by bank transfer, and sees the amount reflected in their balance with a notification. | OP06 |
| FR-06 | A user can receive a QR payment from any wallet or bank, using the interoperable QR standard. | OP07 |
| FR-07 | A user can receive a transfer from another issuer or bank account. | OP09 |

### Epic 3 — Paying and sending

| ID | Requirement | Op |
|---|---|---|
| FR-08 | A user can pay by scanning an interoperable QR code. | OP11 |
| FR-09 | A user can send money to another user of the wallet using a phone number or contact. | OP12 |
| FR-10 | A user can send money to another issuer or to a bank account. | OP13 |
| FR-11 | A user can top up a mobile phone line. | OP15 |

### Epic 4 — Keeping and managing money

| ID | Requirement | Op |
|---|---|---|
| FR-12 | A user can create savings pockets, move money between a pocket and their spending balance, and see each pocket's balance separately. | OP25 |
| FR-13 | A user can save billers and build a list of the household's recurring bills. | OP23 |
| FR-14 | A user can set a due date for each bill and receives a reminder before it is due. | OP22 |
| FR-15 | A user can see a monthly summary of bills: what was due, what was paid, and what is pending. | OP24 |

### Epic 5 — Trust

| ID | Requirement | Op |
|---|---|---|
| FR-16 | A user can see, at any time, how much they can still move today and this month, and what raises the limit. | OP29 |
| FR-17 | Every transaction produces a receipt the user can view and share. | OP30 |
| FR-18 | Every movement in or out of the wallet triggers an instant notification with amount, counterparty and resulting balance. | OP33 |
| FR-19 | A user can freeze their wallet immediately if they lose their phone, from the app on another device or through support. | OP32 |
| FR-20 | A user can report a mistaken transfer from the transaction itself, and track the status of the claim until it is resolved. | OP31 |

## 6. Non-functional requirements

### Regulatory security requirements — BCB Circular CIEX 8/2021, section III

| ID | Requirement | Source |
|---|---|---|
| NFR-01 | Identity is verified before the account is linked to the holder's name, ID and mobile number. | III.1 |
| NFR-02 | Transaction records are kept for at least 10 years. | III.1 |
| NFR-03 | The holder's identity is verified on every transaction. | III.2.a |
| NFR-04 | Payment orders are protected against alteration in processing, transport and storage. | III.2.b |
| NFR-05 | Data is encrypted throughout the transaction. | III.2.c |
| NFR-06 | Neither party can deny having taken part in a transaction. | III.2.d |
| NFR-07 | The service is available on the terms disclosed to users. | III.2.e |
| NFR-08 | Users are prompted to change their password at least every 90 days, and the password is never stored in the app. | III.3 |
| NFR-09 | At least two factors are required to authorize payment orders and to add or change beneficiaries. At least one factor must be single-use and impossible to capture or replay over the internet. | III.4 |
| NFR-10 | Mobile top-ups up to BOB 20 are exempt from two-factor authentication, with fraud monitoring and limits the user can change on request. | III.4–III.5 |
| NFR-11 | A session ends after no more than 60 seconds of inactivity. | III.7 |
| NFR-12 | The wallet informs users about how it works, how to authenticate, changes to the service, and how to file a complaint. | III.6 |

### Product requirements

| ID | Requirement |
|---|---|
| NFR-13 | Notifications for every movement arrive within 5 seconds. |
| NFR-14 | The app runs on Android devices from the last five years and works on slow mobile connections. |
| NFR-15 | All text meets WCAG 2.1 AA contrast, and every flow can be completed with a screen reader. |

## 7. The central trade-off: security rules versus "simple"

The vision promises a wallet simple enough to use without thinking. The regulation requires a second, single-use authentication factor on **every payment order** and a session timeout of **60 seconds**. Taken literally, every QR payment needs an extra step, and a user who pauses to read a bill gets logged out.

How the MVP resolves it:

1. **Make the second factor invisible where the rule allows it.** A cryptographic key bound to the device, unlocked with the user's biometric, can generate the single-use factor without the user typing a code. *Whether this satisfies III.4 has to be confirmed with the regulator before build.* If it does not, the fallback is an SMS or in-app code, and objective 3 (first transaction within 24 hours) is likely to fall.
2. **Use the exemption on purpose.** Top-ups up to BOB 20 need no second factor. Top-ups are frequent and build the habit — they become the fastest flow in the app.
3. **Design for 60-second sessions.** Every core task — check balance, pay by QR, see limits — must fit inside one session. Reading-heavy screens, like the monthly bill summary, keep their content visible after the session ends and ask for authentication only to act.
4. **Accept the cost where the rule leaves no room.** Adding or changing a beneficiary needs two factors under III.4, and so does every later payment to them. The design has to make that step fast, not skip it.

This trade-off is the main input for the flows and the prototype.

## 8. Dependencies

| Dependency | Needed for | Risk |
|---|---|---|
| Issuer license (likely as an ESPM) | Everything | High — gates the whole product; path to be confirmed |
| Identity verification provider | FR-01 | Medium |
| Interoperable QR network access | FR-06, FR-08 | Low — interoperability is mandated |
| Bank transfer rails | FR-05, FR-07, FR-10 | Low |
| Mobile operator top-up integrations | FR-11 | Low |

## 9. Risks and assumptions

| Risk or assumption | If wrong | How we would know |
|---|---|---|
| Trust is the main reason larger amounts stay out of wallets | Trust features will not move balances; the real blocker is elsewhere (salary flows, habit) | Objective 2 stays below target after 60 days |
| A device-bound key counts as a valid second factor | Every payment needs a typed code | Regulator's answer before build |
| Users will maintain a bill list without being able to pay every bill in the app | Segment B features go unused | Share of Segment B users with 3 or more saved bills |
| Notifications for every movement are wanted, not noise | Users disable them | Notification opt-out rate |

## 10. Open questions

- [ ] What license does a new non-bank issuer need, and how long does it take? *(Supreme Decree 5384 of May 7, 2025 and ASFI Resolution 540/2025 to be reviewed.)*
- [ ] Does a device-bound cryptographic key satisfy the single-use factor in III.4?
- [ ] What are the regulated limits for each account tier?
- [ ] What are ASFI's rules for handling customer claims, and their deadlines?
- [ ] Is the trust hypothesis right? To be tested in discovery before the salary and household features are built.

## Sources

- Banco Central de Bolivia — [Circular CIEX N° 8/2021, Requerimientos operativos mínimos de seguridad para instrumentos electrónicos de pago](https://www.bcb.gob.bo/webdocs/circulares_externas/CIEX%20N%C2%B0%208%202021.pdf), section III, Billeteras móviles. Retrieved December 1, 2026.
- Market figures: see `01-market.md`.
