from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from . import rules
from ._money import Number, money, up


@dataclass(frozen=True)
class ESIResult:
    covered: bool
    employee: Decimal
    employer: Decimal


def esi(wages: Number, *, on: date, days: int = 26, disability: bool = False,
        already_covered: bool = False) -> ESIResult:
    """Monthly ESI contributions, each rounded up to the next rupee.

    ``days`` is the number of days the wages were paid for, used for the low-wage
    exemption. Set ``already_covered=True`` when wages crossed the ceiling
    part-way through a contribution period, as cover runs to the period's end.
    """
    amount = money(wages, "wages")
    if on < rules.ESI_RATES_FROM:
        raise ValueError(f"ESI rates are supported from {rules.ESI_RATES_FROM}")
    if not 1 <= days <= 31:
        raise ValueError("days must be between 1 and 31")
    ceiling = rules.ESI_CEILING_DISABILITY if disability else rules.ESI_CEILING
    if amount > ceiling and not already_covered:
        return ESIResult(False, Decimal(0), Decimal(0))
    exempt = amount / days <= rules.ESI_DAILY_EXEMPTION
    employee = Decimal(0) if exempt else up(amount * rules.ESI_EMPLOYEE_RATE)
    return ESIResult(True, employee, up(amount * rules.ESI_EMPLOYER_RATE))
