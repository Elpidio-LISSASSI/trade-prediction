import pytest

from trade_prediction.placements import enregistrer_achats, mesurer_placements


def ouvrir():
    return {"Verse": 400, "Especes": 267.82, "Actions": {"IWDA.AS": 1}}


def test_le_premier_achat_garde_son_vrai_cout():
    placement = mesurer_placements(ouvrir(), {"IWDA.AS": 132.66})[0]

    assert placement["nom"] == "ETF monde"
    assert placement["investi"] == 132.18
    assert placement["gain"] == 0.48


def test_un_achat_ne_change_que_le_placement_achete():
    compte = ouvrir()
    enregistrer_achats(compte, {"4GLD.DE": 2}, {"4GLD.DE": 100})

    assert compte["Especes"] == pytest.approx(67.62)
    assert compte["Actions"] == {"IWDA.AS": 1, "4GLD.DE": 2}
    assert compte["Couts"] == pytest.approx({"IWDA.AS": 132.18, "4GLD.DE": 200.2})


def test_une_baisse_donne_une_perte():
    compte = ouvrir()
    enregistrer_achats(compte, {"4GLD.DE": 2}, {"4GLD.DE": 100})

    placement = mesurer_placements(compte, {"IWDA.AS": 130, "4GLD.DE": 90})[1]

    assert placement["gain"] == -20.2
    assert placement["gain_pourcent"] == -10.09