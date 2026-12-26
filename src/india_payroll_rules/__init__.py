"""Date-aware statutory payroll calculations for India."""
from .epf import EPFResult, epf
from .esi import ESIResult, esi
from .gratuity import GratuityResult, gratuity
from .professional_tax import professional_tax
from .wages import WagesResult, code_wages

__version__ = "0.2.0"
__all__ = ["EPFResult", "ESIResult", "GratuityResult", "WagesResult",
           "code_wages", "epf", "esi", "gratuity", "professional_tax"]
