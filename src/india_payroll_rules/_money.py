from __future__ import annotations

from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal, InvalidOperation

Number = int | str | float | Decimal
RUPEE = Decimal(1)


def money(value: Number, name: str) -> Decimal:
    """Convert to Decimal, rejecting anything that is not a finite amount >= 0."""
    try:
        result = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(f"{name} must be a number, got {value!r}") from None
    if not result.is_finite() or result < 0:
        raise ValueError(f"{name} must be a finite amount of zero or more, got {value!r}")
    return result


def nearest(value: Decimal) -> Decimal:
    return value.quantize(RUPEE, ROUND_HALF_UP)


def up(value: Decimal) -> Decimal:
    return value.quantize(RUPEE, ROUND_CEILING)
