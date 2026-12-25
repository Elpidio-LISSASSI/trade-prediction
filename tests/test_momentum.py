import pandas as pd

from trade_prediction.momentum import classer_par_elan


def test_le_classement_ignore_les_prix_futurs():
    dates = pd.to_datetime(["2024-01-01", "2025-01-01", "2025-01-02"])
    tableau = pd.DataFrame({"A": [100, 150, 1], "B": [100, 120, 999]}, index=dates)

    classement = classer_par_elan(tableau, "2025-01-01")

    assert classement.round(2).to_dict() == {"A": 50, "B": 20}
    assert classement.index[0] == "A"