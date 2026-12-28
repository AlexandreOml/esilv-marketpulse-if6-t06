import pandas as pd
import pytest

from src.data.loader import clean_prices, load_prices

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


# Vérifie qu'une erreur s'affiche si Yahoo ne renvoie rien
def test_empty_download(monkeypatch):
    monkeypatch.setattr("yfinance.download", lambda *args, **kwargs: pd.DataFrame())
    with pytest.raises(ValueError, match="aucune donnée"):
        load_prices()


# Vérifie que les cours de Yahoo sont nettoyés
def test_download(monkeypatch):
    data = pd.concat({"Close": raw}, axis=1)
    monkeypatch.setattr("yfinance.download", lambda *args, **kwargs: data)
    prices = load_prices()
    assert list(prices.columns) == ["S&P 500", "Amazon", "Alphabet"]
    assert len(prices) == 2


# Vérifie que l'erreur donne le nom de la série vide
def test_empty_ticker(monkeypatch):
    data = pd.concat({"Close": raw.assign(GOOGL=None)}, axis=1)
    monkeypatch.setattr("yfinance.download", lambda *args, **kwargs: data)
    with pytest.raises(ValueError, match="Série manquante : GOOGL"):
        load_prices()


# Vérifie qu'une erreur s'affiche si aucune date n'est commune
def test_no_common_date(monkeypatch):
    wrong = raw.tail(2).copy()
    wrong["GOOGL"] = [None, 23]
    data = pd.concat({"Close": wrong}, axis=1)
    monkeypatch.setattr("yfinance.download", lambda *args, **kwargs: data)
    with pytest.raises(ValueError, match="Aucune date commune"):
        load_prices()
