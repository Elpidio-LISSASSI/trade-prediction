from datetime import date

from trade_prediction.historique import charger_historique, noter_valeur


def test_on_garde_une_seule_valeur_par_jour(tmp_path):
    fichier = tmp_path / "historique.json"

    noter_valeur(date(2026, 12, 30), 199.87, 200, fichier)
    noter_valeur(date(2026, 12, 30), 200.17, 200, fichier)
    noter_valeur(date(2026, 12, 31), 201.5, 200, fichier)

    assert charger_historique(fichier) == {
        "2026-12-30": {"valeur": 200.17, "verse": 200},
        "2026-12-31": {"valeur": 201.5, "verse": 200},
    }


def test_un_historique_absent_est_vide(tmp_path):
    assert charger_historique(tmp_path / "absent.json") == {}