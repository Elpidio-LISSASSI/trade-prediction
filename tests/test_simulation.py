import pandas as pd
import pytest

from trade_prediction.simulation import resumer_avenirs, simuler_avenirs


def test_sans_rendement_on_retrouve_ses_versements():
    valeurs = simuler_avenirs([0.0], versement=200, mois=12, tirages=5)

    assert valeurs.tolist() == [2400] * 5


def test_le_rendement_s_applique_apres_chaque_versement():
    valeurs = simuler_avenirs([0.10], versement=100, mois=2, tirages=1)

    assert valeurs.iloc[0] == pytest.approx(231)


def test_le_risque_compte_les_avenirs_sous_les_versements():
    resume = resumer_avenirs(pd.Series([80, 120, 130, 140]), verse=100)

    assert resume["Risque de perte (%)"] == 25