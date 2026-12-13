# Context for Claude Code

This repository is a product case study for Diana Butron's portfolio: **A challenger mobile wallet for Bolivia**. It is an independent product exercise, built with public data from the Banco Central de Bolivia and synthetic data.

## Rules for this repository

- **Language:** everything in the repository is in English. Explanations to Diana can be in Spanish.
- **No employer references.** Never name a current or past employer, internal product names, or anything that suggests this case comes from real employer work. Do not describe the wallet as part of a "super app".
- **Numbers:** every market figure must trace to a BCB source already cited in `docs/`. Figures computed from those numbers are marked *derived*. Targets are proposals, never results. Do not invent figures.
- **Every document** opens with: "Independent product exercise. Built with public and synthetic data; not affiliated with any employer."

## Structure

- `docs/01-06` — the case, in reading order: market, users, vision, prioritization, MVP scope, PRD
- `data/` — BCB figures (`data_bcb.csv`) and the 34 operations with RICE scores
- `charts/` — rebuilt by `python scripts/make_charts.py`
- `features/` — 13 user stories (US-01 to US-13) in Gherkin; each scenario is marked with a `# US-xx` comment
- `.github/issues.json` — the backlog; `python scripts/create_issues.py` turns it into GitHub Issues

## Decisions already made (do not reopen without Diana)

- Target segments: A (everyday QR user) and B (household bill manager). C is out of scope.
- Prioritization method: RICE, applied to all 34 operations.
- MVP: the top 19 operations by RICE.
- North Star: value moved per active user per month.
