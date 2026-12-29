import pandas as pd
import pytest

from trade_prediction.examen_momentum import mesurer_ecarts


def test_on_choisit_la_plus_forte_et_on_paie_les_frais_une_fois():
    jours = pd.date_range("2020-01-01", "2020-05-01", freq="MS")
    prix = pd.DataFrame(
        {"FORTE": [100, 110, 121, 133.1, 146.41], "PLATE": [100] * 5}, index=jours
    )

    ecarts = mesurer_ecarts(prix, nombre=1, mois=1)

    assert ecarts.index[0] == pd.Timestamp("2020-03-01")
    assert ecarts.tolist() == pytest.approx([4.8, 5.0])