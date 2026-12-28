import pandas as pd

from src.analytics.risk import beta, correlation, drawdown, volatility

prices = pd.DataFrame(
    {"S&P 500": [100, 110, 99], "Amazon": [100, 120, 96], "Alphabet": [100, 105, 99.75]}
)


# amazon bouge deux fois plus que le marché
def test_beta():
    result = beta(prices)["Amazon"]
    assert round(result, 3) == 2


# amazon passe de 120 à 96
def test_drawdown():
    result = drawdown(prices)["Amazon"].min()
    assert round(result, 3) == -0.2


# alphabet suit le marché
def test_correlation():
    result = correlation(prices)["Alphabet"]
    assert round(result, 3) == 1


# volatilité calculée à la main
def test_volatility():
    result = volatility(prices)["S&P 500"]
    assert round(result, 3) == 2.245


# indice qui ne bouge pas
def test_flat_market():
    flat = pd.DataFrame({"S&P 500": [100, 100, 100], "Amazon": [100, 120, 96]})
    result = beta(flat)["Amazon"]
    assert pd.isna(result)


# pas assez de cours
def test_few_prices():
    short = pd.DataFrame({"S&P 500": [100, 110], "Amazon": [100, 120]})
    result = volatility(short)["Amazon"]
    assert pd.isna(result)
