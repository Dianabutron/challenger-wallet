"""
Create the MVP backlog as GitHub Issues from .github/issues.json.

Requires the GitHub CLI (gh), authenticated:  gh auth login
Usage, from the repository root:              python scripts/create_issues.py

Safe to run twice: labels that exist are updated, and issues whose title
already exists in the repository are skipped.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LABELS = {
    "mvp": ("C1440E", "In the MVP release"),
    "epic: account": ("1D4ED8", "Account and access"),
    "epic: money-in": ("0E7490", "Money in"),
    "epic: paying": ("7C3AED", "Paying and sending"),
    "epic: managing": ("15803D", "Keeping and managing money"),
    "epic: trust": ("B45309", "Trust"),
    "segment: A": ("6B7280", "Everyday QR user"),
    "segment: B": ("9CA3AF", "Household bill manager"),
}


def gh(*args):
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"gh {' '.join(args[:2])} failed:\n{result.stderr.strip()}")
    return result.stdout


def main():
    gh("auth", "status")

    for name, (color, description) in LABELS.items():
        gh("label", "create", name, "--color", color,
           "--description", description, "--force")
    print(f"{len(LABELS)} labels ready")

    existing = {i["title"] for i in json.loads(
        gh("issue", "list", "--state", "all", "--limit", "200", "--json", "title"))}

    with open(os.path.join(ROOT, ".github", "issues.json"), encoding="utf-8") as fh:
        issues = json.load(fh)

    created = 0
    for issue in issues:
        if issue["title"] in existing:
            print("skip  ", issue["title"])
            continue
        args = ["issue", "create", "--title", issue["title"], "--body", issue["body"]]
        for label in issue["labels"]:
            args += ["--label", label]
        url = gh(*args).strip()
        created += 1
        print("create", issue["title"], "->", url)

    print(f"\nDone: {created} created, {len(issues) - created} already existed.")


if __name__ == "__main__":
    main()
