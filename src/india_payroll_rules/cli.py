from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from datetime import date

from . import code_wages, epf, esi, gratuity, professional_tax


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="india-payroll", description="Statutory payroll calculations for India")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("wages", help="Labour Code wages with the 50%% test")
    p.add_argument("--basic", required=True)
    p.add_argument("--da", default="0")
    p.add_argument("--retaining", default="0")
    p.add_argument("--exclusions", default="0")

    p = sub.add_parser("epf", help="EPF, EPS, EDLI and admin charges")
    p.add_argument("wages")
    p.add_argument("--on", type=date.fromisoformat, default=date.today())
    p.add_argument("--full-wages", action="store_true", help="contribute on wages above the ceiling")
    p.add_argument("--no-eps", action="store_true")

    p = sub.add_parser("esi", help="ESI contributions")
    p.add_argument("wages")
    p.add_argument("--on", type=date.fromisoformat, default=date.today())
    p.add_argument("--days", type=int, default=26)
    p.add_argument("--disability", action="store_true")
    p.add_argument("--already-covered", action="store_true")

    p = sub.add_parser("gratuity", help="gratuity on exit")
    p.add_argument("wages")
    p.add_argument("--joined", type=date.fromisoformat, required=True)
    p.add_argument("--last-day", type=date.fromisoformat, required=True)
    p.add_argument("--fixed-term", action="store_true")
    p.add_argument("--reason", choices=["exit", "death", "disablement"], default="exit")

    p = sub.add_parser("pt", help="professional tax for a month")
    p.add_argument("salary")
    p.add_argument("--state", required=True, help="AP, GJ, KA, MH, TS or WB")
    p.add_argument("--on", type=date.fromisoformat, default=date.today())
    p.add_argument("--sex", choices=["male", "female"], help="required for MH")

    a = parser.parse_args(argv)
    try:
        if a.command == "wages":
            result = code_wages(basic=a.basic, da=a.da, retaining=a.retaining, exclusions=a.exclusions)
        elif a.command == "epf":
            result = epf(a.wages, on=a.on, restrict_to_ceiling=not a.full_wages, eps_member=not a.no_eps)
        elif a.command == "esi":
            result = esi(a.wages, on=a.on, days=a.days, disability=a.disability, already_covered=a.already_covered)
        elif a.command == "pt":
            tax = professional_tax(a.salary, state=a.state, on=a.on, sex=a.sex)
            print(json.dumps({"professional_tax": str(tax)}, indent=2))
            return
        else:
            result = gratuity(a.wages, joined=a.joined, last_day=a.last_day,
                              fixed_term=a.fixed_term, reason=a.reason)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(asdict(result), default=str, indent=2))


if __name__ == "__main__":
    main()
