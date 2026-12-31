from trade_prediction.repartition import choisir_achats

POIDS = {"MONDE": 0.6, "OR": 0.4}
PRIX = {"MONDE": 100, "OR": 100}


def ouvrir(especes, **actions):
    return {"Verse": 0, "Especes": especes, "Actions": actions}


def test_un_compte_vide_respecte_les_proportions():
    assert choisir_achats(ouvrir(1010), PRIX, POIDS) == {"MONDE": 6, "OR": 4}


def test_on_achete_d_abord_ce_qui_est_en_retard():
    assert choisir_achats(ouvrir(150, MONDE=5), PRIX, POIDS) == {"OR": 1}


def test_sans_assez_d_argent_on_attend_le_mois_suivant():
    compte = ouvrir(50, MONDE=1)

    assert choisir_achats(compte, PRIX, POIDS) == {}
    assert compte["Especes"] == 50