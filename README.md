# India Payroll Rules

Small, dependency-free Python library for India's statutory payroll calculations: EPF, EPS, EDLI, ESI, gratuity, professional tax and the Labour Code definition of wages.

Rates depend on the date you pass, so arrears and back-dated payroll use the rule that applied then. For example, the EPF ceiling moves from ₹15,000 to ₹25,000 on 17 September 2026, and West Bengal's professional tax slabs change on 1 October 2026.

## Install

```bash
pip install git+https://github.com/reward763ai-blip/india-payroll-rules
```

Needs Python 3.10 or later.

## Use

```python
from datetime import date
from india_payroll_rules import code_wages, epf, esi, gratuity, professional_tax

w = code_wages(basic=20000, exclusions=40000)
w.wages            # 30000: 10,000 added back by the 50% test

r = epf(w.wages, on=date(2026, 10, 1))
r.employee_epf     # 3000
r.employer_eps     # 2083

esi(18000, on=date(2026, 10, 1)).employee   # 135

gratuity(w.wages, joined=date(2018, 4, 1), last_day=date(2025, 12, 31)).amount   # 138462

professional_tax(45000, state="WB", on=date(2026, 10, 1))   # 140
```

Or from the command line:

```bash
india-payroll epf 25000 --on 2026-10-01
india-payroll pt 45000 --state MH --sex female --on 2027-02-28
india-payroll gratuity 30000 --joined 2018-04-01 --last-day 2025-12-31
```

Amounts are `Decimal`, never floats.

## Professional tax

Monthly deductions for Andhra Pradesh (AP), Gujarat (GJ), Karnataka (KA), Maharashtra (MH), Telangana (TS) and West Bengal (WB), from April 2023.

## Not covered yet

Income tax, professional tax in other states, labour welfare fund, and bonus. [RULES.md](RULES.md) lists the sources and the points where the law is unclear.

## Contributing

Corrections to a rule are the most useful contribution. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

For information only, not legal or tax advice. Check results against the current notifications before running payroll.

MIT licensed.
