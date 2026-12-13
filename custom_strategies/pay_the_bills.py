
import numpy as np
import pandas as pd

from helpers.registry import register_target_weight


# Common experimental settings
COMMON = dict(
    symbols=["SPY"],
    cash_symbol="BIL",
    signal_symbols={},
    cost_bps={"SPY": 5.0, "BIL": 1.0},
    band=0.02,
    portfolio_name="Pay the Bills",
    report_periods={
        "Financial Crisis": ("2008-01-01", "2009-12-31"),
        "Development": ("2008-01-01", "2018-12-31"),
        "Later Period": ("2019-01-01", None),
        "Rate Hike Cycle": ("2022-01-01", "2023-12-31"),
    },
)


# Strategy A: Static allocation
@register_target_weight(
    name="PTB Static",
    params={"equity_weight": 0.20},
    description="Fixed equity exposure funded by Treasury bills.",
    **COMMON,
)
def ptb_static(data, equity_weight=0.20, **kwargs):
    close = data["SPY"]["Close"]

    return pd.DataFrame(
        {"SPY": equity_weight},
        index=close.index,
    )


# Strategy B: Trend following
@register_target_weight(
    name="PTB Trend",
    params={"equity_weight": 0.20, "window": 200},
    description="Equity exposure conditional on long-term trend.",
    **COMMON,
)
def ptb_trend(data, equity_weight=0.20, window=200, **kwargs):
    close = data["SPY"]["Close"]
    sma = close.rolling(window).mean()

    weight = pd.Series(
        np.where(close > sma, equity_weight, 0.0),
        index=close.index,
    ).where(sma.notna())

    return pd.DataFrame({
        "SPY": weight,
        "sma": sma,
    })


# Strategy C: Volatility targeting
@register_target_weight(
    name="PTB Volatility",
    params={
        "target_vol": 0.04,
        "window": 63,
        "max_weight": 0.40,
    },
    description="Dynamic equity exposure targeting low volatility.",
    **COMMON,
)
def ptb_volatility(
    data,
    target_vol=0.04,
    window=63,
    max_weight=0.40,
    **kwargs,
):
    close = data["SPY"]["Close"]

    realized_vol = (
        close.pct_change(fill_method=None)
        .rolling(window)
        .std()
        * np.sqrt(252)
    )

    weight = (
        target_vol / realized_vol.replace(0, np.nan)
    ).clip(lower=0, upper=max_weight)

    return pd.DataFrame({
        "SPY": weight,
        "realized_vol": realized_vol,
    })
