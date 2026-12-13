# A challenger mobile wallet for Bolivia

> **Independent product exercise.** Built with public and synthetic data; not affiliated with any employer.

A product case study, from market sizing to a prioritized MVP and testable requirements, for a new non-bank mobile wallet in Bolivia.

## The problem

Mobile wallets in Bolivia already carry **42% of retail transactions but under 8% of their value** (Banco Central de Bolivia, first half of 2026). People use them for small, frequent payments and keep larger money — salary, rent, household bills — in bank channels.

**Design question:** how might a new mobile wallet become the place people keep and move larger amounts, without losing the speed that won the small payments?

![Mobile wallet transaction value, 2022–2025](charts/01-valor-billetera-movil.svg)

## Approach

| Step | Output | File |
|---|---|---|
| 1. Size the market with public data | Four charts and the thesis | [`docs/01-market.md`](docs/01-market.md) |
| 2. Define who it is for | Three segments as hypotheses; MVP serves two | [`docs/02-users.md`](docs/02-users.md) |
| 3. Set the vision | Three principles, a North Star and four objectives with metrics | [`docs/03-vision.md`](docs/03-vision.md) |
| 4. Prioritize | 34 operations ranked with RICE | [`docs/04-prioritization.md`](docs/04-prioritization.md) |
| 5. Cut the MVP | 19 operations, and what was left out and why | [`docs/05-mvp-scope.md`](docs/05-mvp-scope.md) |
| 6. Specify | PRD with 20 functional and 15 non-functional requirements | [`docs/06-prd.md`](docs/06-prd.md) |
| 7. Make it testable | 13 user stories, 16 scenarios in Gherkin | [`features/`](features/) |

The backlog lives in this repository's **Issues**, one per user story, each traced to its requirement and RICE rank.

## Key findings

1. **Trust ranks first, and it is cheap.** A visible limits screen, receipts and a notification for every movement are the top three operations by RICE.
2. **The core bets are not ready to build.** Salary deposit and paying on behalf of family rank 30th and 29th: high impact, but unvalidated. The MVP builds the trust foundation; discovery tests the bets.
3. **Regulation and simplicity collide.** The central bank requires a second, single-use factor on every payment order and a 60-second session timeout. The PRD proposes how to meet both without losing the "simple" principle — see [section 7 of the PRD](docs/06-prd.md#7-the-central-trade-off-security-rules-versus-simple).

## Repository

```
docs/       The case, in reading order (01 to 06)
data/       BCB figures and the 34 scored operations
charts/     Market charts (SVG)
scripts/    make_charts.py — rebuilds the charts from data/
features/   User stories and acceptance criteria in Gherkin
```

Rebuild the charts:

```bash
pip install matplotlib
python scripts/make_charts.py
```

## Sources

All market figures come from the Banco Central de Bolivia: the *Informe de Vigilancia del Sistema de Pagos 2025*, the *Informe de Estabilidad Financiera* (July 2026) and the monthly payment-system bulletins. Security requirements come from BCB Circular CIEX N° 8/2021. Full links are in each document.

Figures marked *derived* are my own arithmetic on published data. Targets are proposals, not results.

---

**Diana Butron** · Product Owner · Cochabamba, Bolivia · Available for remote work (GMT-4)
