import json

import pandas as pd

from trade_prediction.tableau import (
    enregistrer_tableau,
    preparer_compte,
    preparer_titre,
)


def test_preparer_compte_additionne_les_placements():
    compte = {
        "Verse": 400,
        "Especes": 67.62,
        "Actions": {"IWDA.AS": 1, "4GLD.DE": 2},
        "Couts": {"IWDA.AS": 132.18, "4GLD.DE": 200.2},
    }

    resultat = preparer_compte(compte, {"IWDA.AS": 132.66, "4GLD.DE": 90})

    assert resultat["valeur"] == 380.28
    assert resultat["parts"] == 1
    assert [placement["gain"] for placement in resultat["placements"]] == [0.48, -20.2]


def test_un_titre_peut_etre_enregistre_puis_relu(tmp_path):
    jours = pd.date_range("2026-11-01", periods=40)
    cours = pd.DataFrame({"Close": range(40)}, index=jours)
    mouvement = pd.Series(
        {"Prix": 700.0, "Variation (%)": -0.8, "Ampleur": -1.5, "Heure": "29/12 09:25"}
    )

    fichier = tmp_path / "tableau.json"
    enregistrer_tableau(preparer_titre("MC.PA", mouvement, cours), fichier)
    titre = json.loads(fichier.read_text(encoding="utf-8"))

    assert titre["nom"] == "LVMH"
    assert titre["devise"] == "€"
    assert titre["ampleur"] == 1.5
    assert len(titre["courbe"]) == 30