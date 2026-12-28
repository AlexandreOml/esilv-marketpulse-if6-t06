import pandas as pd
import pytest

from src.data.loader import clean_prices

# dates dans le désordre, le 5 en double, un cours manquant le 7
raw = pd.DataFrame(
    {
        "^SP500TR": [102, 100, 101, 103],
        "AMZN": [51, 50, 52, None],
        "GOOGL": [21, 20, 22, 23],
    },
    index=pd.to_datetime(["2026-01-06", "2026-01-05", "2026-01-05", "2026-01-07"]),
)


# Vérifie que les dates sont dans l'ordre
def test_sorted_dates():
    prices = clean_prices(raw)
    assert prices.index.is_monotonic_increasing


# Vérifie qu'une date en double garde seulement le dernier cours
def test_duplicate_date():
    prices = clean_prices(raw)
    assert prices.loc["2026-01-05", "Amazon"] == 52


# Vérifie qu'une date avec un cours manquant est supprimée
def test_missing_price():
    prices = clean_prices(raw)
    assert pd.Timestamp("2026-01-07") not in prices.index


# Vérifie qu'une date avec un cours nul ou négatif est supprimée
@pytest.mark.parametrize("price", [0, -5])
def test_invalid_price(price):
    wrong = raw.copy()
    wrong.loc["2026-01-06", "AMZN"] = price
    prices = clean_prices(wrong)
    assert pd.Timestamp("2026-01-06") not in prices.index


# Vérifie qu'une erreur s'affiche s'il manque une série
def test_missing_ticker():
    with pytest.raises(ValueError):
        clean_prices(raw.drop(columns="GOOGL"))
