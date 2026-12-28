import pandas as pd


def check_prices(prices):
    if prices.empty:
        raise ValueError("Aucun cours disponible")
    if "S&P 500" not in prices.columns:
        raise ValueError("Il manque les cours du S&P 500")


# rendement par rapport à la veille
def daily_returns(prices):
    check_prices(prices)
    return prices / prices.shift(1) - 1


# rendement sur toute la période
def cumulative_performance(prices):
    check_prices(prices)
    return prices.iloc[-1] / prices.iloc[0] - 1


# toutes les séries démarrent à 100
def base_100(prices):
    check_prices(prices)
    return prices / prices.iloc[0] * 100


# écart avec l'indice en points
def gap_to_benchmark(prices):
    check_prices(prices)
    returns = cumulative_performance(prices)
    index_return = returns["S&P 500"]
    return (returns.drop("S&P 500") - index_return) * 100


if __name__ == "__main__":
    # cours inventés, en attendant ceux de Lucas
    prices = pd.DataFrame(
        {
            "S&P 500": [5000, 5200, 5500],
            "Amazon": [200, 180, 250],
            "Alphabet": [100, 105, 104],
        }
    )
    print("Performance cumulée, en %")
    print((cumulative_performance(prices) * 100).round(2))
    print("Écart avec l'indice, en points")
    print(gap_to_benchmark(prices).round(2))
