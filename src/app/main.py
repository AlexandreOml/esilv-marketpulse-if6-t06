import argparse
import logging

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.performance import (
    base_100,
    cumulative_performance,
    gap_to_benchmark,
)
from src.app.colors import COLORS
from src.app.risk_view import (
    drawdown_figure,
    quality_block,
    returns_figure,
    risk_block,
)
from src.data.loader import clean_prices, download_prices, load_sample
from src.data.quality import quality_report

logger = logging.getLogger(__name__)


def get_prices(force_sample=False):
    reason = "Mode hors ligne"

    if not force_sample:
        try:
            raw = download_prices()
            prices = clean_prices(raw)

            if prices.empty:
                raise ValueError("Aucune date commune aux trois séries")

            return raw, prices, "Source : Yahoo Finance"

        except ValueError as error:
            logger.exception("Données Yahoo Finance invalides")
            reason = str(error)

        except Exception:
            logger.exception("Échec du chargement Yahoo Finance")
            reason = "Yahoo Finance indisponible"

    try:
        raw = load_sample()
        prices = clean_prices(raw)

        if prices.empty:
            raise ValueError("Échantillon vide")

        return raw, prices, f"DONNÉES D'EXEMPLE — {reason}"

    except Exception:
        logger.exception("Échec du chargement hors ligne")
        return pd.DataFrame(), pd.DataFrame(), "Aucune donnée disponible"


def filter_period(prices, months):
    if prices.empty:
        return prices

    end = prices.index.max()
    start = end - pd.DateOffset(months=months)

    return prices.loc[prices.index >= start]


def make_figure(prices, view):
    fig = go.Figure()

    if prices.empty:
        fig.add_annotation(
            text="Aucune donnée disponible",
            showarrow=False,
        )
        return fig

    values = base_100(prices)

    if view == "gap":
        values = values.subtract(values["S&P 500"], axis=0)
        unit = "Écart avec l'indice (points)"
    else:
        unit = "Base 100"

    for name in values.columns:
        fig.add_trace(
            go.Scatter(
                x=values.index,
                y=values[name],
                name=name,
                mode="lines",
                line={"color": COLORS[name], "width": 2},
            )
        )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Date",
        yaxis_title=unit,
        hovermode="x unified",
        legend={"orientation": "h"},
    )

    return fig


def make_cards(prices):
    performances = cumulative_performance(prices) * 100
    gaps = gap_to_benchmark(prices)

    cards = []

    for name, value in performances.items():
        color = "positive" if value >= 0 else "negative"

        if name == "S&P 500":
            gap_text = "Indice de référence"
        else:
            gap_text = f"Écart : {gaps[name]:+.2f} points".replace(".", ",")

        cards.append(
            html.Div(
                [
                    html.H3(name),
                    html.H2(f"{value:+.2f} %".replace(".", ","), className=color),
                    html.P(gap_text),
                ],
                className="performance-card",
            )
        )

    return cards


# contenu de la page selon la période et la vue
def update_page(prices, months, view):
    selected = filter_period(prices, months)

    if selected.empty:
        return make_figure(selected, view), [], "Aucune donnée disponible", []

    # graphique et unité selon la vue
    if view == "returns":
        figure = returns_figure(selected)
        unit = "%"
    elif view == "drawdown":
        figure = drawdown_figure(selected)
        unit = "%"
    elif view == "gap":
        figure = make_figure(selected, view)
        unit = "Points"
    else:
        figure = make_figure(selected, view)
        unit = "Base 100"

    first = selected.index.min().strftime("%d/%m/%Y")
    last = selected.index.max().strftime("%d/%m/%Y")

    details = f"Période : {first} au {last} | Fréquence : journalière | Unité : {unit}"

    return figure, make_cards(selected), details, risk_block(selected)


def create_app(raw, prices, source):
    app = Dash(__name__)

    # rapport de qualité si on a des données
    quality = []
    if not prices.empty:
        quality = quality_block(quality_report(raw, prices))

    app.title = "MarketPulse"

    app.layout = html.Div(
        [
            html.H1("MarketPulse"),
            html.P("Amazon et Alphabet face au S&P 500"),
            html.Div(source, className="data-source"),
            html.Div(
                [
                    html.Div(
                        [
                            html.Label("Période"),
                            dcc.Dropdown(
                                id="period",
                                options=[
                                    {"label": "3 mois", "value": 3},
                                    {"label": "6 mois", "value": 6},
                                    {"label": "1 an", "value": 12},
                                    {"label": "3 ans", "value": 36},
                                    {"label": "5 ans", "value": 60},
                                ],
                                value=12,
                                clearable=False,
                            ),
                        ]
                    ),
                    html.Div(
                        [
                            html.Label("Vue"),
                            dcc.Dropdown(
                                id="view",
                                options=[
                                    {
                                        "label": "Base 100",
                                        "value": "base100",
                                    },
                                    {
                                        "label": "Écart avec l'indice",
                                        "value": "gap",
                                    },
                                    {
                                        "label": "Rendements journaliers",
                                        "value": "returns",
                                    },
                                    {"label": "Drawdown", "value": "drawdown"},
                                ],
                                value="base100",
                                clearable=False,
                            ),
                        ]
                    ),
                ],
                className="filters",
            ),
            html.Div(id="cards", className="cards"),
            dcc.Graph(id="chart"),
            html.P(id="details"),
            html.Div(id="risk"),
            html.Div(quality, id="quality"),
            html.P(
                "L'indice est le S&P 500 dividendes réinvestis (^SP500TR), "
                "son niveau est différent de celui cité dans la presse."
            ),
            html.P(
                "Les performances passées ne prédisent pas les performances futures."
            ),
        ],
        className="dashboard",
    )

    @app.callback(
        Output("chart", "figure"),
        Output("cards", "children"),
        Output("details", "children"),
        Output("risk", "children"),
        Input("period", "value"),
        Input("view", "value"),
    )
    def update_dashboard(months, view):
        return update_page(prices, months, view)

    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()

    raw, prices, source = get_prices(args.sample)
    app = create_app(raw, prices, source)
    app.run(host="127.0.0.1", port=8050, debug=False)
