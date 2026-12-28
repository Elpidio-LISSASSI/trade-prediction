from trade_prediction.compte import acheter, ouvrir_compte, verser
from trade_prediction.registre import charger_compte, enregistrer_compte


def test_sans_fichier_on_ouvre_un_compte_vide(tmp_path):
    assert charger_compte(tmp_path / "compte.json") == ouvrir_compte()


def test_on_retrouve_le_compte_enregistre(tmp_path):
    fichier = tmp_path / "compte.json"
    compte = ouvrir_compte()
    verser(compte, 250)
    acheter(compte, "ETF", 100)

    enregistrer_compte(compte, fichier)

    assert charger_compte(fichier) == compte