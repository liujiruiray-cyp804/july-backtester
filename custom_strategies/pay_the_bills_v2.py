
import numpy as np
import pandas as pd

from helpers.registry import register_target_weight
from custom_strategies.pay_the_bills import COMMON


@register_target_weight(
    name="PTB Hysteresis",
    params={
        "equity_weight": 0.20,
        "window": 200,
        "buffer": 0.01,
    },
    description="Trend-following strategy with a hysteresis buffer.",
    **COMMON
)
def ptb_hysteresis(
    data,
    equity_weight=0.20,
    window=200,
    buffer=0.01,
    **kwargs
):
    """Generate target weights using a two-threshold trend signal."""

    close = data["SPY"]["Close"]
    sma = close.rolling(window).mean()

    upper = sma * (1 + buffer)
    lower = sma * (1 - buffer)

    weights = pd.Series(np.nan, index=close.index)
    invested = False

    for i in range(len(close)):
        if pd.isna(sma.iloc[i]) or pd.isna(close.iloc[i]):
            continue

        if close.iloc[i] > upper.iloc[i]:
            invested = True
        elif close.iloc[i] < lower.iloc[i]:
            invested = False

        weights.iloc[i] = equity_weight if invested else 0.0

    return pd.DataFrame({
        "SPY": weights,
        "sma": sma,
        "upper_band": upper,
        "lower_band": lower,
    })
