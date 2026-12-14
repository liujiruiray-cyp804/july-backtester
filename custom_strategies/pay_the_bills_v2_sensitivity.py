from helpers.registry import register_target_weight
from custom_strategies.pay_the_bills import COMMON
from custom_strategies.pay_the_bills_v2 import ptb_hysteresis


@register_target_weight(
    name="PTB Hysteresis Buffer Low",
    params={"equity_weight": 0.20, "window": 200, "buffer": 0.005},
    description="Hysteresis sensitivity: 0.5% buffer.",
    **COMMON
)
def ptb_buffer_low(data, **kwargs):
    return ptb_hysteresis(data, **kwargs)


@register_target_weight(
    name="PTB Hysteresis Buffer High",
    params={"equity_weight": 0.20, "window": 200, "buffer": 0.02},
    description="Hysteresis sensitivity: 2% buffer.",
    **COMMON
)
def ptb_buffer_high(data, **kwargs):
    return ptb_hysteresis(data, **kwargs)


@register_target_weight(
    name="PTB Hysteresis SMA Short",
    params={"equity_weight": 0.20, "window": 150, "buffer": 0.01},
    description="Hysteresis sensitivity: 150-day SMA.",
    **COMMON
)
def ptb_sma_short(data, **kwargs):
    return ptb_hysteresis(data, **kwargs)


@register_target_weight(
    name="PTB Hysteresis SMA Long",
    params={"equity_weight": 0.20, "window": 250, "buffer": 0.01},
    description="Hysteresis sensitivity: 250-day SMA.",
    **COMMON
)
def ptb_sma_long(data, **kwargs):
    return ptb_hysteresis(data, **kwargs)