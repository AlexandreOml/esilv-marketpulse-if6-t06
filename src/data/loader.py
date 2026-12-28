import pandas as pd
import yfinance as yf

TICKERS = {"^SP500TR": "S&P 500", "AMZN": "Amazon", "GOOGL": "Alphabet"}


# Permet de telecharger les prix des actions depuis Yahoo finance et les nettoyer
# télécharge cinq ans de cours ajustés, sans la séance du jour
def download_prices():
    today = pd.Timestamp.now(tz="America/New_York").date()
    start = today - pd.DateOffset(years=5)
    data = yf.download(list(TICKERS), start=start, end=today, auto_adjust=True)
    if data.empty:
        raise ValueError("Yahoo Finance ne renvoie aucune donnée")
    return data["Close"]


# télécharge les cours puis les nettoie
def load_prices():
    prices = clean_prices(download_prices())
    if prices.empty:
        raise ValueError("Aucune date commune aux trois séries")
    return prices


# Permet de charger un échantillon de données pour les tests
def load_sample():
    return pd.read_csv("data/sample_prices.csv", index_col="Date", parse_dates=True)


# garde les dates communes aux trois séries
def clean_prices(raw):
    for ticker in TICKERS:
        if ticker not in raw.columns:
            raise ValueError(f"Série manquante : {ticker}")

    prices = raw[list(TICKERS)].rename(columns=TICKERS)
    prices = prices.sort_index()
    prices = prices[~prices.index.duplicated(keep="last")]
    prices = prices.dropna()
    return prices


if __name__ == "__main__":
    print(load_prices())
