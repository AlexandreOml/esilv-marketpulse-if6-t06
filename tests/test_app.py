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
