# volatilité annualisée
def volatility(prices):
    returns = prices.pct_change()
    return returns.std() * 252**0.5


# baisse depuis le dernier plus haut
def drawdown(prices):
    highest = prices.cummax()
    return prices / highest - 1


# sensibilité au marché
def beta(prices):
    returns = prices.pct_change()
    market = returns["S&P 500"]
    return returns.cov()["S&P 500"] / market.var()


# lien avec le marché
def correlation(prices):
    returns = prices.pct_change()
    return returns.corr()["S&P 500"]
