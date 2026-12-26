# Contributing

1. Open an issue first for a rule change, with the notification number or section and the effective date.
2. Put statutory values in `src/india_payroll_rules/rules.py` with their effective date. Keep old values so past periods still calculate.
3. Add a test with a worked example, and update `RULES.md`.
4. Run the tests:

```bash
pip install -e ".[dev]"
pytest
```

Never include real employee data in issues, tests or pull requests.
