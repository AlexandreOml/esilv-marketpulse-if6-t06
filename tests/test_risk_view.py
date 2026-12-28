import pandas as pd

from src.app.risk_view import (
    EXPLANATIONS,
    quality_block,
    risk_block,
    risk_table,
    show_number,
    show_percent,
)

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


# virgule française et tiret si vide
def test_show_values():
    assert show_percent(-0.2) == "-20,0 %"
    assert show_number(2) == "2,00"
    assert show_percent(float("nan")) == "–"
    assert show_number(float("nan")) == "–"


# les chiffres d'amazon sont sur la page
def test_risk_block():
    text = str(risk_block(prices))
    assert "-20,0 %" in text
    assert "2,00" in text


# séances retirées et valeurs manquantes sur la page
def test_quality_block():
    report = {
        "received": 5,
        "kept": 3,
        "removed": 2,
        "missing": {"AMZN": 1, "GOOGL": 0},
        "first_date": pd.Timestamp("2026-01-05"),
        "last_date": pd.Timestamp("2026-01-07"),
    }
    text = str(quality_block(report))
    assert "2 retirées" in text
    assert "05/01/2026" in text
    assert "Amazon : 1 valeurs manquantes" in text
