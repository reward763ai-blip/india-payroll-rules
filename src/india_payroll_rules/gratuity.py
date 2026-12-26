from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal
from typing import Literal

from . import rules
from ._money import Number, money, nearest

Reason = Literal["exit", "death", "disablement"]


@dataclass(frozen=True)
class GratuityResult:
    eligible: bool
    years_counted: int
    amount: Decimal
    capped: bool


def _add_months(start: date, months: int) -> date:
    year, month0 = divmod(start.year * 12 + start.month - 1 + months, 12)
    return date(year, month0 + 1, min(start.day, calendar.monthrange(year, month0 + 1)[1]))


def gratuity(wages: Number, *, joined: date, last_day: date, fixed_term: bool = False,
             reason: Reason = "exit") -> GratuityResult:
    """Gratuity for a monthly-rated employee: wages / 26 x 15 x years.

    ``wages`` is the last drawn monthly wage as the Codes define it (see
    ``code_wages``). A final part-year counts only when it is over six months.
    ``fixed_term`` is for contracts that ran to expiry. Only exits on or after
    21 November 2025 are supported.
    """
    amount = money(wages, "wages")
    if last_day < joined:
        raise ValueError("last_day is before joined")
    if last_day < rules.CODES_IN_FORCE:
        raise ValueError(f"Only exits from {rules.CODES_IN_FORCE} are supported")
    if reason not in ("exit", "death", "disablement"):
        raise ValueError(f"Unknown reason: {reason!r}")

    end = last_day + timedelta(days=1)  # the last working day counts as service
    completed = 0
    while _add_months(joined, 12 * (completed + 1)) <= end:
        completed += 1
    over_six_months = end > _add_months(joined, 12 * completed + 6)
    years = completed + int(over_six_months)

    minimum = 0 if reason != "exit" else 1 if fixed_term else 5
    if completed < minimum:
        return GratuityResult(False, 0, Decimal(0), False)
    raw = nearest(amount * 15 * years / 26)
    return GratuityResult(True, years, min(raw, rules.GRATUITY_CEILING),
                          raw > rules.GRATUITY_CEILING)
