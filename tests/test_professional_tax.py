import json
from datetime import date

import pytest

from india_payroll_rules import professional_tax
from india_payroll_rules.cli import main

OCT, FEB = date(2026, 10, 31), date(2027, 2, 28)


@pytest.mark.parametrize("state,on,sex,cases", [
    ("AP", OCT, None, {15000: 0, 15001: 150, 20000: 150, 20001: 200}),
    ("TS", FEB, None, {15000: 0, 15001: 150, 20000: 150, 20001: 200}),
    ("GJ", OCT, None, {12000: 0, 12001: 200}),
    ("KA", OCT, None, {24999: 0, "24999.99": 0, 25000: 200}),
    ("KA", FEB, None, {24999: 0, 25000: 300}),
    ("KA", date(2025, 2, 28), None, {24999: 0, 25000: 200}),
    ("MH", OCT, "male", {7500: 0, 7501: 175, 10000: 175, 10001: 200}),
    ("MH", FEB, "male", {7500: 0, 7501: 175, 10000: 175, 10001: 300}),
    ("MH", OCT, "female", {25000: 0, 25001: 200}),
    ("MH", FEB, "female", {25000: 0, 25001: 300}),
    ("WB", date(2026, 9, 30), None,
     {10000: 0, 10001: 110, 15001: 130, 25000: 130, 25001: 150, 40000: 150, 40001: 200}),
    ("WB", date(2026, 10, 1), None,
     {20000: 0, 20001: 100, 30001: 140, 50000: 140, 50001: 170, 100000: 170, 100001: 208}),
])
def test_slabs(state, on, sex, cases):
    for salary, tax in cases.items():
        assert professional_tax(salary, state=state, on=on, sex=sex) == tax, (state, on, salary)


@pytest.mark.parametrize("state,expected", [("KA", 2500), ("MH", 2500), ("WB", 2496), ("AP", 2400)])
def test_annual_total_within_constitutional_limit(state, expected):
    months = [date(2026, 10, 1), date(2026, 11, 1), date(2026, 12, 1)] + [date(2027, m, 1) for m in range(1, 10)]
    assert sum(professional_tax(200000, state=state, on=m, sex="male") for m in months) == expected


@pytest.mark.parametrize("kwargs", [
    {"state": "DL", "on": OCT}, {"state": "MH", "on": OCT}, {"state": "KA", "on": date(2023, 3, 31)},
])
def test_unsupported_input_rejected(kwargs):
    with pytest.raises(ValueError):
        professional_tax(50000, **kwargs)


def test_cli(capsys):
    main(["pt", "45000", "--state", "mh", "--sex", "female", "--on", "2027-02-28"])
    assert json.loads(capsys.readouterr().out) == {"professional_tax": "300"}
