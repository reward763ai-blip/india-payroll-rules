"""Statutory values with their effective dates. Change law here, not in the calculators.

Sources for every value are listed in RULES.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

CODES_IN_FORCE = date(2025, 11, 21)

# (effective from, monthly ceiling), oldest first
EPF_CEILING = (
    (date(2014, 9, 1), Decimal(15000)),
    (date(2026, 9, 17), Decimal(25000)),
)
EPF_RATE = Decimal("0.12")
EPS_RATE = Decimal("0.0833")
EDLI_RATE = Decimal("0.005")
EPF_ADMIN_RATE = Decimal("0.005")
EPF_RATES_FROM = date(2018, 6, 1)  # admin charge fell to 0.5% on this date

ESI_RATES_FROM = date(2019, 7, 1)
ESI_EMPLOYEE_RATE = Decimal("0.0075")
ESI_EMPLOYER_RATE = Decimal("0.0325")
ESI_CEILING = Decimal(21000)
ESI_CEILING_DISABILITY = Decimal(25000)
ESI_DAILY_EXEMPTION = Decimal(176)

GRATUITY_CEILING = Decimal(2000000)


@dataclass(frozen=True)
class PTSchedule:
    """One state's monthly slabs from a date. Each slab is (threshold, tax), lowest first."""
    start: date
    slabs: tuple[tuple[int, int], ...]
    female_slabs: tuple[tuple[int, int], ...] = ()
    february_top: int = 0  # top-slab tax in February, when it differs
    threshold_included: bool = False  # True when a slab reads "X and above"


PROFESSIONAL_TAX_FROM = date(2023, 4, 1)  # earliest date supported, not when the tax began
_TELUGU_STATES = (PTSchedule(PROFESSIONAL_TAX_FROM, ((15000, 150), (20000, 200))),)
PROFESSIONAL_TAX = {
    "AP": _TELUGU_STATES,
    "TS": _TELUGU_STATES,
    "GJ": (PTSchedule(PROFESSIONAL_TAX_FROM, ((12000, 200),)),),
    "KA": (
        PTSchedule(PROFESSIONAL_TAX_FROM, ((25000, 200),), threshold_included=True),
        PTSchedule(date(2025, 4, 1), ((25000, 200),), february_top=300, threshold_included=True),
    ),
    "MH": (PTSchedule(PROFESSIONAL_TAX_FROM, ((7500, 175), (10000, 200)),
                      female_slabs=((25000, 200),), february_top=300),),
    "WB": (
        PTSchedule(PROFESSIONAL_TAX_FROM, ((10000, 110), (15000, 130), (25000, 150), (40000, 200))),
        PTSchedule(date(2026, 10, 1), ((20000, 100), (30000, 140), (50000, 170), (100000, 208))),
    ),
}


def epf_ceiling(on: date) -> Decimal:
    for start, ceiling in reversed(EPF_CEILING):
        if on >= start:
            return ceiling
    raise ValueError(f"No EPF ceiling on record for {on}; records start {EPF_CEILING[0][0]}")
