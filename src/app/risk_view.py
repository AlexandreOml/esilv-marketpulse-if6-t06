import pandas as pd
import plotly.express as px

from src.analytics.performance import daily_returns
from src.analytics.risk import beta, correlation, drawdown, volatility


# tableau des indicateurs de risque
def risk_table(prices):
    worst = drawdown(prices).min()
    return pd.DataFrame(
        {
            "Volatilité": volatility(prices),
            "Drawdown max": worst,
            "Bêta": beta(prices),
            "Corrélation": correlation(prices),
        }
    )


# graphique des rendements journaliers
def returns_figure(prices):
    figure = px.line(daily_returns(prices) * 100, title="Rendements journaliers")
    figure.update_layout(
        xaxis_title="Date", yaxis_title="Rendement en %", legend_title=""
    )
    return figure


# graphique du drawdown
def drawdown_figure(prices):
    figure = px.line(drawdown(prices) * 100, title="Drawdown")
    figure.update_layout(xaxis_title="Date", yaxis_title="Baisse en %", legend_title="")
    return figure
