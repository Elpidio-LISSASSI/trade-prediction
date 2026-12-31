import pandas as pd
import pytest

from trade_prediction.melange import est_retenu, mesurer, reequilibrer, simuler

POIDS = pd.Series({"A": 0.5, "B": 0.5})


def test_le_reequilibrage_vend_ce_qui_a_monte_et_paie_les_frais():
    montants = reequilibrer(pd.Series({"A": 120.0, "B": 80.0}), POIDS)

    assert montants["A"] == montants["B"]
    assert montants.sum() == pytest.approx(200 - 40 * 0.001)


def test_un_seul_placement_suit_son_prix():
    jours = pd.bdate_range("2020-01-01", periods=60)
    prix = pd.DataFrame({"A": range(100, 160)}, index=jours)

    valeurs = simuler(prix, pd.Series({"A": 1.0}))

    assert valeurs.iloc[-1] == pytest.approx(159)


def test_la_pire_chute_part_du_sommet():
    chute = mesurer(pd.Series([100, 120, 90, 110]))["Pire chute (%)"]

    assert chute == pytest.approx(-25)


def test_un_melange_qui_chute_autant_est_ecarte():
    monde = {"Pire chute (%)": -30, "Gain par unité de risque": 0.5}
    melange = {"Pire chute (%)": -29, "Gain par unité de risque": 0.9}

    assert not est_retenu(melange, monde)