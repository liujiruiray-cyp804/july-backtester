
from helpers.registry import register_target_weight
from custom_strategies.pay_the_bills import COMMON, ptb_trend

@register_target_weight(
    name="PTB Trend 150",
    params={"equity_weight": 0.20, "window": 150},
    description="150-day trend sensitivity test.",
    **COMMON
)
def ptb_trend_150(data, **kwargs):
    return ptb_trend(data, **kwargs)

@register_target_weight(
    name="PTB Trend 250",
    params={"equity_weight": 0.20, "window": 250},
    description="250-day trend sensitivity test.",
    **COMMON
)
def ptb_trend_250(data, **kwargs):
    return ptb_trend(data, **kwargs)
