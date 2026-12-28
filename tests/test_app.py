import pandas as pd
import pytest

from src.app import main as dashboard


@pytest.fixture
def prices():
    return pd.DataFrame(
        {
            "S&P 500": [100, 105, 110],
            "Amazon": [100, 110, 120],
            "Alphabet": [100, 95, 90],
        },
        index=pd.to_datetime(["2024-01-02", "2024-12-01", "2025-01-02"]),
    )


def test_filter_period(prices):
    selected = dashboard.filter_period(prices, 3)

    assert len(selected) == 2


def test_base100_figure(prices):
    figure = dashboard.make_figure(prices, "base100")

    assert len(figure.data) == 3

    for trace in figure.data:
        assert trace.y[0] == pytest.approx(100)


def test_gap_figure(prices):
    figure = dashboard.make_figure(prices, "gap")

    assert figure.data[0].y[-1] == pytest.approx(0)
    assert figure.data[1].y[-1] == pytest.approx(10)
    assert figure.data[2].y[-1] == pytest.approx(-20)


def test_sample_mode(monkeypatch):
    def forbidden():
        pytest.fail("Yahoo Finance ne doit pas être appelé")

    monkeypatch.setattr(dashboard, "download_prices", forbidden)

    raw, prices, source = dashboard.get_prices(force_sample=True)

    assert not raw.empty
    assert not prices.empty
    assert "DONNÉES D'EXEMPLE" in source


def test_yahoo_fallback(monkeypatch):
    def unavailable():
        raise ConnectionError("Yahoo indisponible")

    monkeypatch.setattr(dashboard, "download_prices", unavailable)

    raw, prices, source = dashboard.get_prices()

    assert not raw.empty
    assert not prices.empty
    assert "DONNÉES D'EXEMPLE" in source


def test_no_data(monkeypatch):
    def unavailable():
        raise ConnectionError("Données indisponibles")

    monkeypatch.setattr(dashboard, "download_prices", unavailable)
    monkeypatch.setattr(dashboard, "load_sample", unavailable)

    raw, prices, source = dashboard.get_prices()

    assert raw.empty
    assert prices.empty
    assert "Aucune donnée disponible" in source


# cours inventés sur un an
@pytest.fixture
def year_prices():
    dates = pd.to_datetime(
        ["2025-01-02", "2025-06-02", "2025-11-03", "2025-12-01", "2026-01-02"]
    )
    return pd.DataFrame(
        {
            "S&P 500": [100, 110, 105, 115, 120],
            "Amazon": [100, 120, 90, 110, 130],
            "Alphabet": [100, 95, 105, 100, 90],
        },
        index=dates,
    )


# changer la période change toute la page
def test_change_period(year_prices):
    figure1, cards1, details1, risk1 = dashboard.update_page(year_prices, 3, "base100")
    figure2, cards2, details2, risk2 = dashboard.update_page(year_prices, 12, "base100")
    assert len(figure1.data[0].x) == 3
    assert len(figure2.data[0].x) == 5
    assert "03/11/2025" in details1
    assert "02/01/2025" in details2
    assert str(cards1) != str(cards2)
    assert str(risk1) != str(risk2)


# changer la vue change le graphique et l'unité
def test_change_view(year_prices):
    units = {"base100": "Base 100", "gap": "Points", "returns": "%", "drawdown": "%"}
    titles = []
    for view, unit in units.items():
        figure, cards, details, risk = dashboard.update_page(year_prices, 12, view)
        titles.append(figure.layout.yaxis.title.text)
        assert len(figure.data) == 3
        assert len(cards) == 3
        assert details.endswith(unit)
        assert "Volatilité" in str(risk)
    assert titles == [
        "Base 100",
        "Écart avec l'indice (points)",
        "Rendement en %",
        "Baisse en %",
    ]


# la page le dit quand il n'y a pas de données
def test_no_data_page():
    figure, cards, details, risk = dashboard.update_page(pd.DataFrame(), 12, "base100")
    assert len(figure.data) == 0
    assert cards == []
    assert details == "Aucune donnée disponible"
    assert risk == []


# les menus sont bien reliés à la page
def test_menus():
    raw, prices, source = dashboard.get_prices(force_sample=True)
    app = dashboard.create_app(raw, prices, source)
    names = []
    for callback in app.callback_map.values():
        for menu in callback["inputs"]:
            names.append(menu["id"])
    assert names == ["period", "view"]
