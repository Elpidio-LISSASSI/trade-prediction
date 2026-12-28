import pytest

from trade_prediction.compte import acheter, calculer_valeur, ouvrir_compte, verser


def test_on_achete_des_parts_entieres_et_on_garde_le_reste():
    compte = ouvrir_compte()
    verser(compte, 250)

    assert acheter(compte, "ETF", 100) == 2
    assert compte["Especes"] == pytest.approx(49.8)


def test_seuls_les_frais_manquent_juste_apres_l_achat():
    compte = ouvrir_compte()
    verser(compte, 250)
    acheter(compte, "ETF", 100)

    assert calculer_valeur(compte, {"ETF": 100}) == pytest.approx(249.8)