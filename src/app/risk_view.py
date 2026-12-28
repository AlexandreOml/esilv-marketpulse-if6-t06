import pandas as pd
import plotly.express as px
from dash import html

from src.analytics.performance import daily_returns
from src.analytics.risk import beta, correlation, drawdown, volatility
from src.app.colors import COLORS
from src.data.loader import TICKERS

# une phrase simple par indicateur
EXPLANATIONS = {
    "Volatilité annualisée": "Plus elle est élevée, plus le cours bouge fort d'un jour à l'autre",
    "Drawdown max": "Si on avait acheté au plus haut, c'est le plus qu'on aurait pu perdre",
    "Bêta": "Quand l'indice prend 1 %, l'action prend en moyenne ce pourcentage",
    "Corrélation": "Proche de 1, l'action suit l'indice ; proche de 0, il n'y a pas de lien net",
}


# tableau des indicateurs de risque
def risk_table(prices):
    worst = drawdown(prices).min()
    return pd.DataFrame(
        {
            "Volatilité annualisée": volatility(prices),
            "Drawdown max": worst,
            "Bêta": beta(prices),
            "Corrélation": correlation(prices),
        }
    )


# graphique des rendements journaliers
def returns_figure(prices):
    figure = px.line(
        daily_returns(prices) * 100, color_discrete_map=COLORS, template="plotly_white"
    )
    figure.update_layout(
        xaxis_title="Date", yaxis_title="Rendement en %", legend_title=""
    )
    return figure


# graphique du drawdown
def drawdown_figure(prices):
    figure = px.line(
        drawdown(prices) * 100, color_discrete_map=COLORS, template="plotly_white"
    )
    figure.update_layout(xaxis_title="Date", yaxis_title="Baisse en %", legend_title="")
    return figure


# nombre avec une virgule ou un tiret si vide
def show_number(value):
    if pd.isna(value):
        return "–"
    return f"{value:.2f}".replace(".", ",")


# pourcentage avec une virgule ou un tiret si vide
def show_percent(value):
    if pd.isna(value):
        return "–"
    return f"{value * 100:.1f} %".replace(".", ",")


# tableau de risque pour la page
def risk_block(prices):
    table = risk_table(prices)
    lines = [
        html.Tr(
            [
                html.Th("Série"),
                html.Th("Volatilité annualisée"),
                html.Th("Drawdown max"),
                html.Th("Bêta"),
                html.Th("Corrélation"),
            ]
        )
    ]
    for name in table.index:
        row = table.loc[name]
        lines.append(
            html.Tr(
                [
                    html.Td(name),
                    html.Td(show_percent(row["Volatilité annualisée"])),
                    html.Td(show_percent(row["Drawdown max"])),
                    html.Td(show_number(row["Bêta"])),
                    html.Td(show_number(row["Corrélation"])),
                ]
            )
        )
    sentences = []
    for name, sentence in EXPLANATIONS.items():
        sentences.append(html.P(f"{name} : {sentence}"))
    return html.Div([html.H2("Risque"), html.Table(lines), html.Div(sentences)])


# rapport de qualité pour la page
def quality_block(report):
    dates = f"Du {report['first_date']:%d/%m/%Y} au {report['last_date']:%d/%m/%Y}"
    counts = f"{report['received']} séances reçues, {report['kept']} gardées, {report['removed']} retirées"
    lines = []
    for ticker, count in report["missing"].items():
        lines.append(html.P(f"{TICKERS[ticker]} : {count} valeurs manquantes"))
    return html.Div(
        [html.H2("Qualité des données"), html.P(dates), html.P(counts), html.Div(lines)]
    )
