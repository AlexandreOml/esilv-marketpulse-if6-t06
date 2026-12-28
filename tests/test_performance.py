import pandas as pd
import pytest

from src.analytics.performance import (
    base_100,
    cumulative_performance,
    daily_returns,
    gap_to_benchmark,
)

prices = pd.DataFrame(
    {
        "S&P 500": [5000, 5200, 5500],
        "Amazon": [200, 180, 250],
        "Alphabet": [100, 105, 104],
    }
)


# amazon passe de 200 à 180
def test_daily_returns():
    result = daily_returns(prices)["Amazon"]
    assert result.iloc[1] == pytest.approx(-0.10)


# amazon passe de 200 à 250
def test_cumulative_performance():
    result = cumulative_performance(prices)["Amazon"]
    assert result == pytest.approx(0.25)


# les trois séries démarrent à 100
def test_base_100():
    result = base_100(prices)
    assert (result.iloc[0] == 100).all()
    assert result["Amazon"].iloc[-1] == pytest.approx(125)


# amazon bat l'indice, alphabet non
def test_gap_to_benchmark():
    result = gap_to_benchmark(prices)
    assert result["Amazon"] == pytest.approx(15)
    assert result["Alphabet"] == pytest.approx(-6)


# aucun cours
def test_empty_prices():
    with pytest.raises(ValueError, match="Aucun cours"):
        cumulative_performance(pd.DataFrame())


# indice absent
def test_missing_index():
    with pytest.raises(ValueError, match="S&P 500"):
        gap_to_benchmark(prices.drop(columns="S&P 500"))
