import pandas as pd
import pytest


def test_daily_return():
    prices = pd.Series([100, 110])
    returns = prices.pct_change()

    assert returns.iloc[1] == pytest.approx(0.10)
