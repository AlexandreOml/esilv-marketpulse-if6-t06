import pandas as pd

from src.app.risk_view import EXPLANATIONS, risk_table

prices = pd.DataFrame(
    {"S&P 500": [100, 110, 99], "Amazon": [100, 120, 96], "Alphabet": [100, 105, 99.75]}
)


# pire baisse et bêta d'amazon
def test_risk_table():
    table = risk_table(prices)
    assert round(table["Drawdown max"]["Amazon"], 3) == -0.2
    assert round(table["Bêta"]["Amazon"], 3) == 2


# une phrase pour chaque colonne
def test_explanations():
    table = risk_table(prices)
    assert list(EXPLANATIONS) == list(table.columns)
