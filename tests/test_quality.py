import pandas as pd

from src.data.quality import quality_report

raw = pd.DataFrame(
    {
        "S&P 500": [5000, 5200, 5500],
        "Amazon": [200, 180, 250],
        "Alphabet": [100, 105, 104],
    },
    index=pd.to_datetime(["2026-12-01", "2026-12-02", "2026-12-03"]),
)


# rien à retirer
def test_complete_data():
    result = quality_report(raw, raw)
    assert result["received"] == 3
    assert result["kept"] == 3
    assert result["removed"] == 0
    assert result["first_date"] == pd.Timestamp("2026-12-01")
    assert result["last_date"] == pd.Timestamp("2026-12-03")


# amazon n'a pas de cours le 2 décembre
def test_missing_value():
    missing = raw.copy()
    missing.loc["2026-12-02", "Amazon"] = None
    result = quality_report(missing, missing.dropna())
    assert result["removed"] == 1
    assert result["missing"] == {"S&P 500": 0, "Amazon": 1, "Alphabet": 0}


# le 3 décembre apparaît deux fois
def test_duplicate_date():
    double = pd.concat([raw, raw.tail(1)])
    clean = double[~double.index.duplicated()]
    result = quality_report(double, clean)
    assert result["received"] == 4
    assert result["kept"] == 3
    assert result["removed"] == 1
