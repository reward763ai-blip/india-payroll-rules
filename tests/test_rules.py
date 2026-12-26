import json
from datetime import date
from decimal import Decimal as D

import pytest

from india_payroll_rules import code_wages, epf, esi, gratuity
from india_payroll_rules.cli import main

NOW = date(2026, 10, 1)


@pytest.mark.parametrize("wages,full,expected", [
    (12000, False, (1440, 1000, 440)),
    (20000, False, (2400, 1666, 734)),
    (25000, False, (3000, 2083, 917)),
    (60000, False, (3000, 2083, 917)),
    (60000, True, (7200, 2083, 5117)),
])
def test_epf_published_examples(wages, full, expected):
    r = epf(wages, on=NOW, restrict_to_ceiling=not full)
    assert (r.employee_epf, r.employer_eps, r.employer_epf) == expected


def test_epf_ceiling_changes_on_17_september_2026():
    before, after = epf(30000, on=date(2026, 9, 16)), epf(30000, on=date(2026, 9, 17))
    assert (before.employee_epf, before.employer_eps) == (1800, 1250)
    assert (after.employee_epf, after.employer_eps) == (3000, 2083)


def test_epf_employer_total_and_non_eps_member():
    assert epf(25000, on=NOW).employer_total == 3250
    r = epf(25000, on=NOW, eps_member=False)
    assert (r.employer_eps, r.employer_epf) == (0, 3000)


def test_esi_rounds_up_and_stops_at_ceiling():
    assert esi(21000, on=NOW) == type(esi(1, on=NOW))(True, D(158), D(683))
    assert not esi(21001, on=NOW).covered
    assert esi(21001, on=NOW, already_covered=True).covered
    assert esi(25000, on=NOW, disability=True).covered


def test_esi_low_wage_exemption():
    assert esi(176 * 26, on=NOW).employee == 0
    assert esi(176 * 26, on=NOW).employer > 0
    assert esi(176 * 26 + 1, on=NOW).employee > 0


def test_code_wages():
    r = code_wages(basic=20000, exclusions=40000)
    assert (r.total_remuneration, r.added_back, r.wages) == (60000, 10000, 30000)
    assert code_wages(basic=30000, exclusions=30000).added_back == 0


@pytest.mark.parametrize("joined,last,fixed,years,amount", [
    (date(2018, 4, 1), date(2025, 12, 31), False, 8, 138462),  # 7y 9m
    (date(2024, 5, 1), date(2025, 12, 31), True, 2, 34615),    # 1y 8m
    (date(2024, 9, 1), date(2025, 12, 31), True, 1, 17308),    # 1y 4m
    (date(2025, 2, 1), date(2025, 12, 31), True, 0, 0),        # 11m
    (date(2024, 7, 1), date(2025, 12, 31), True, 1, 17308),    # exactly 1y 6m
    (date(2021, 1, 2), date(2025, 12, 31), False, 0, 0),       # a day short of 5y
    (date(2021, 1, 1), date(2025, 12, 31), False, 5, 86538),
])
def test_gratuity(joined, last, fixed, years, amount):
    r = gratuity(30000, joined=joined, last_day=last, fixed_term=fixed)
    assert (r.years_counted, r.amount, r.eligible) == (years, amount, years > 0)


def test_gratuity_death_cap_and_leap_day():
    j, l = date(2024, 1, 1), date(2025, 12, 31)
    assert gratuity(26000, joined=j, last_day=l, reason="death").amount == 30000
    r = gratuity(500000, joined=date(2000, 1, 1), last_day=l)
    assert (r.amount, r.capped) == (2000000, True)
    assert gratuity(26000, joined=date(2020, 2, 29), last_day=date(2026, 2, 27)).years_counted == 6


@pytest.mark.parametrize("bad", [-1, "abc", "NaN", "Infinity"])
def test_bad_amounts_rejected(bad):
    with pytest.raises(ValueError):
        epf(bad, on=NOW)


def test_unsupported_dates_rejected():
    with pytest.raises(ValueError):
        epf(1, on=date(2018, 5, 31))
    with pytest.raises(ValueError):
        esi(1, on=date(2019, 6, 30))
    with pytest.raises(ValueError):
        gratuity(1, joined=date(2010, 1, 1), last_day=date(2025, 11, 20))


def test_cli(capsys):
    main(["epf", "25000", "--on", "2026-10-01"])
    assert json.loads(capsys.readouterr().out)["employer_eps"] == "2083"
