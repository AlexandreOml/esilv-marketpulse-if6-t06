import pandas as pd
import plotly.express as px

from src.analytics.performance import daily_returns
from src.analytics.risk import beta, correlation, drawdown, volatility

# une phrase simple par indicateur
EXPLANATIONS = {
    "Volatilité": "Plus elle est élevée, plus le cours bouge fort d'un jour à l'autre",
    "Drawdown max": "Si on avait acheté au plus haut, c'est le plus qu'on aurait pu perdre",
    "Bêta": "Quand l'indice prend 1 %, l'action prend en moyenne ce pourcentage",
    "Corrélation": "Proche de 1, l'action suit l'indice ; proche de 0, il n'y a pas de lien net",
}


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
