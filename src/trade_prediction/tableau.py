import json
from pathlib import Path

from trade_prediction.bilan import lire_heure
from trade_prediction.collecte import obtenir_cours
from trade_prediction.compte import calculer_valeur
from trade_prediction.config import NOMS, PERIODE, REFERENCE
from trade_prediction.direct import lire_dernier_prix
from trade_prediction.historique import noter_valeur
from trade_prediction.messages import trouver_devise
from trade_prediction.placements import mesurer_placements
from trade_prediction.registre import charger_compte

FICHIER = Path("data/tableau/tableau.json")
JOURS_REFERENCE = 252
JOURS_TITRE = 30


def preparer_courbe(cours, jours):
    recents = cours["Close"].tail(jours)
    return [[str(jour.date()), round(float(prix), 2)] for jour, prix in recents.items()]


def preparer_titre(symbole, mouvement, cours):
    return {
        "nom": NOMS.get(symbole, symbole),
        "prix": float(mouvement["Prix"]),
        "devise": trouver_devise(symbole),
        "variation": float(mouvement["Variation (%)"]),
        "ampleur": abs(float(mouvement["Ampleur"])),
        "heure": mouvement["Heure"],
        "courbe": preparer_courbe(cours, JOURS_TITRE),
    }


def lire_prix(symboles):
    return {symbole: float(lire_dernier_prix(symbole)[0]) for symbole in symboles}


def preparer_compte(compte, prix):
    return {
        "valeur": round(float(calculer_valeur(compte, prix)), 2),
        "verse": compte["Verse"],
        "especes": round(float(compte["Especes"]), 2),
        "parts": compte["Actions"].get(REFERENCE, 0),
        "placements": mesurer_placements(compte, prix),
    }


def enregistrer_tableau(tableau, fichier=FICHIER):
    fichier.parent.mkdir(parents=True, exist_ok=True)
    brouillon = fichier.with_suffix(".tmp")
    brouillon.write_text(json.dumps(tableau, ensure_ascii=False), encoding="utf-8")
    brouillon.replace(fichier)


def publier_tableau(mouvements):
    maintenant = lire_heure()
    compte_brut = charger_compte()
    compte = preparer_compte(compte_brut, lire_prix(compte_brut["Actions"]))
    historique = noter_valeur(maintenant.date(), compte["valeur"], compte["verse"])
    titres = [
        preparer_titre(symbole, mouvement, obtenir_cours(symbole, PERIODE))
        for symbole, mouvement in mouvements.iterrows()
    ]
    cours_reference = obtenir_cours(REFERENCE, PERIODE)
    enregistrer_tableau(
        {
            "mis_a_jour": maintenant.isoformat(),
            "compte": compte,
            "historique": historique,
            "reference": preparer_courbe(cours_reference, JOURS_REFERENCE),
            "titres": titres,
        }
    )