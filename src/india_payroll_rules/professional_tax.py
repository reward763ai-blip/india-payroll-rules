from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Literal

from . import rules
from ._money import Number, money

Sex = Literal["male", "female"]


def professional_tax(salary: Number, *, state: str, on: date, sex: Sex | None = None) -> Decimal:
    """Professional tax to deduct from one month's gross salary.

    ``state`` is a two-letter code: AP, GJ, KA, MH, TS or WB. ``sex`` is required
    for Maharashtra, whose slabs differ for men and women, and ignored elsewhere.
    Personal exemptions such as age or disability are for the caller to apply.
    """
    amount = money(salary, "salary")
    code = state.upper()
    if code not in rules.PROFESSIONAL_TAX:
        raise ValueError(f"State {state!r} is not supported; use one of {', '.join(sorted(rules.PROFESSIONAL_TAX))}")
    if on < rules.PROFESSIONAL_TAX_FROM:
        raise ValueError(f"Professional tax is supported from {rules.PROFESSIONAL_TAX_FROM}")
    if code == "MH" and sex not in ("male", "female"):
        raise ValueError("Maharashtra needs sex='male' or sex='female'")

    schedule = next(s for s in reversed(rules.PROFESSIONAL_TAX[code]) if on >= s.start)
    slabs = schedule.female_slabs if sex == "female" and schedule.female_slabs else schedule.slabs
    tax = Decimal(0)
    for threshold, slab_tax in slabs:
        if amount > threshold or (schedule.threshold_included and amount == threshold):
            tax = Decimal(slab_tax)
    if on.month == 2 and schedule.february_top and tax == slabs[-1][1]:
        return Decimal(schedule.february_top)
    return tax
