"""Exit-policy selection inspired by secPhan 2.0.0.

The policy chooses a measured symbol rule first, then a measured asset-type
rule, and finally the chart timeframe. It does not execute an exit.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class ExitRule:
    use_lower_timeframe: bool
    source: str
    sample_note: str = ""


def select_exit_rule(symbol_rule: Optional[ExitRule], type_rule: Optional[ExitRule],
                     chart_rule: ExitRule) -> ExitRule:
    if symbol_rule is not None:
        return symbol_rule
    if type_rule is not None:
        return type_rule
    return chart_rule
