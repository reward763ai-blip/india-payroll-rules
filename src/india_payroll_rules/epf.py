from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from . import rules
from ._money import Number, money, nearest


@dataclass(frozen=True)
class EPFResult:
    ceiling: Decimal
    pf_wages: Decimal
    employee_epf: Decimal
    employer_eps: Decimal
    employer_epf: Decimal
    edli: Decimal
    admin: Decimal

    @property
    def employer_total(self) -> Decimal:
        return self.employer_eps + self.employer_epf + self.edli + self.admin


def epf(wages: Number, *, on: date, restrict_to_ceiling: bool = True,
        eps_member: bool = True) -> EPFResult:
    """Monthly EPF, EPS, EDLI and admin charges for one member, using the ceiling on ``on``.

    Set ``eps_member=False`` for anyone not in the pension scheme; the whole
    employer 12% then goes to EPF. The admin charge is per member: the
    establishment-level monthly minimum is not applied here.
    """
    amount = money(wages, "wages")
    if on < rules.EPF_RATES_FROM:
        raise ValueError(f"EPF rates are supported from {rules.EPF_RATES_FROM}")
    ceiling = rules.epf_ceiling(on)
    capped = min(amount, ceiling)
    pf_wages = capped if restrict_to_ceiling else amount
    share = nearest(pf_wages * rules.EPF_RATE)
    eps = nearest(capped * rules.EPS_RATE) if eps_member else Decimal(0)
    return EPFResult(
        ceiling=ceiling, pf_wages=pf_wages, employee_epf=share,
        employer_eps=eps, employer_epf=share - eps,
        edli=nearest(capped * rules.EDLI_RATE),
        admin=nearest(pf_wages * rules.EPF_ADMIN_RATE),
    )
