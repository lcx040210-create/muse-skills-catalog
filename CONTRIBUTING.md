# Contributing

Thanks for helping keep the Muse Skills Catalog accurate.

## Add a skill

Open an issue or PR with:

- Repository URL (`owner/name`)
- One line on what the skill does
- Suggested category (one of the 14 in `categories/`)
- Whether it contains a `SKILL.md` (and its path, if not at the root)

Inclusion criteria: the repository must be a skill (or skill collection/tooling) for Meta's Muse agent, publicly accessible, and not a duplicate of an existing entry. Repositories that merely mention "muse" in an unrelated sense (music, art, other products) are out of scope.

## Fix an entry

Wrong category, dead link, misleading annotation, missing caution — PRs against `data/skills.json` are welcome. Please keep `data/skills.csv` in sync, or note in the PR that it needs regeneration.

## Data rules

- `full_name` must be unique across the catalog.
- Do not edit star counts or timestamps by hand; they come from the scan.
- Annotations (`intro_zh`, `suitable_for`, `caution`) should be factual and specific — what it does, who it suits, what to watch out for. No marketing copy.
- Never add credentials, tokens, private links, or personal data.

## Before submitting

```bash
python3 scripts/validate.py
```

CI runs the same check on every PR.
