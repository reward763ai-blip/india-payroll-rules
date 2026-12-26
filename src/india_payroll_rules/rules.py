"""Statutory values with their effective dates. Change law here, not in the calculators.

Sources for every value are listed in RULES.md.
"""
from __future__ import annotations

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


def epf_ceiling(on: date) -> Decimal:
    for start, ceiling in reversed(EPF_CEILING):
        if on >= start:
            return ceiling
    raise ValueError(f"No EPF ceiling on record for {on}; records start {EPF_CEILING[0][0]}")
