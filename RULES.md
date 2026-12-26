# Rules and sources

Checked on 26 December 2026, using published secondary sources that cite the notifications. The gazette text itself has not been checked line by line. Corrections with a gazette reference are welcome.

| Rule | Value | Reference | Read at |
|---|---|---|---|
| EPF/EPS/EDLI ceiling | ₹15,000 to 16 Sep 2026; ₹25,000 from 17 Sep 2026 | S.O. 5109(E) | [CAclubindia](https://www.caclubindia.com/articles/epf-wage-ceiling-increased-to-rs-25-000-from-rs-15-000-new-rules-from-17th-september-2026-56352.asp) |
| EPF rates | 12% + 12%; EPS 8.33%, EDLI 0.5%, admin 0.5% | | [IncorpX](https://www.incorpx.io/blog/epf-contribution-rates) |
| ESI rates | 0.75% employee, 3.25% employer, rounded up | Rule 19, Social Security (Central) Rules, 2026 | [Lexcomply](https://lexcomply.com/feeds/esic-applicability-contribution-rates) |
| ESI ceiling | ₹21,000; ₹25,000 with disability | S.O. 6339(E) | [Lexcomply](https://lexcomply.com/feeds/esic-applicability-contribution-rates) |
| ESI low-wage exemption | Average daily wage up to ₹176 | | [CalcGuru](https://calcguru.in/esi/) |
| Wages and the 50% test | Excess of exclusions over 50% is added back | s.2(88), Code on Social Security, 2020 | [TaxGuru](https://taxguru.in/?p=1108057) |
| Gratuity | wages / 26 × 15 × years, cap ₹20 lakh | s.53; rule 33(1)(a) | [TaxGuru](https://taxguru.in/?p=1108057) |

## Choices made where the position is unclear

- **September 2026 EPF:** the notification does not say how to split the month. The library applies the ceiling in force on the date you pass.
- **EPF and EPS rounding:** nearest rupee, with the employer's EPF share taking the balance of 12%.
- **Exactly six extra months:** not rounded up for gratuity, following "more than six months". Some summaries say "six months or more".
- **Fixed-term employee who resigns early:** entitlement is not settled. `fixed_term=True` is meant for contracts that ran to expiry.
- **Four years and 240 days:** some courts have accepted this as five years. The library uses five full years.
- **Admin charge:** calculated per member. The establishment's monthly minimum is not applied.
