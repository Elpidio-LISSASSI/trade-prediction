import pandas as pd
import pytest

from trade_prediction.conseils import preparer_conseil


def test_le_conseil_respecte_le_budget_et_montre_le_risque():
    prix = [100] * 252 + [80, 120]
    cours = pd.DataFrame({"Close": prix})

    conseil = preparer_conseil(cours, prix=120, budget=250)

    assert conseil["Parts"] == 2
    assert conseil["Annees gagnantes (%)"] == pytest.approx(50)
    assert conseil["Pire annee (%)"] == pytest.approx(-20)
    assert conseil["Pire baisse (%)"] == pytest.approx(-20)