from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from ._money import Number, money


@dataclass(frozen=True)
class WagesResult:
    total_remuneration: Decimal
    added_back: Decimal
    wages: Decimal


def code_wages(*, basic: Number, da: Number = 0, retaining: Number = 0,
               exclusions: Number = 0) -> WagesResult:
    """Monthly wages under the Labour Codes, with the 50% test.

    ``exclusions`` is the total of items that count towards the 50% test: HRA,
    conveyance, overtime, commission, statutory bonus, employer PF and so on.
    Leave out gratuity, employer ESI and retrenchment compensation.
    """
    included = money(basic, "basic") + money(da, "da") + money(retaining, "retaining")
    excluded = money(exclusions, "exclusions")
    total = included + excluded
    added = max(Decimal(0), excluded - total / 2)
    return WagesResult(total, added, included + added)
