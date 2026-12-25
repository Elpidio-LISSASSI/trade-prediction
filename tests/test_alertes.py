import pandas as pd

from trade_prediction.alertes import mesurer_mouvements, trouver_alertes


def creer_cours(dernier_prix):
    prix = [100, 101] * 40 + [dernier_prix]
    dates = pd.date_range("2026-01-01", periods=len(prix))
    return pd.DataFrame({"Close": prix}, index=dates)


def test_seul_le_mouvement_inhabituel_declenche_une_alerte():
    cours = {"CALME": creer_cours(100), "CHUTE": creer_cours(90)}

    alertes = trouver_alertes(mesurer_mouvements(cours))

    assert alertes.index.tolist() == ["CHUTE"]