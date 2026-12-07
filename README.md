# Warranty Administration Toolkit

Review generic contract and claim discrepancies. A local-first, review-only starter with fictional data and portable AI skill instructions.

## Quick start
Requires Python 3.10+; standard library only. From the repository root:

```sh
python toolkit.py sample.csv
python -m unittest -v
```

## Files
- toolkit.py: deterministic analysis
- sample.csv: fictional input example and schema
- test_toolkit.py: sample-result test (not yet executed)
- SKILL.md: portable agent instructions
- INTEGRATIONS.md: ChatGPT and Claude setup guidance

## Scope and limitations
Review contract status against claim event date, coverage terms and accounting ledger. A cancelled status alone does not establish ineligibility. No automated claim denials, payments or reserve decisions. No live integrations, no account changes, no model API calls. Keep private exports outside this repository. Tests and installation require verification.
