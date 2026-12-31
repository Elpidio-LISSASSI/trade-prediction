from trade_prediction.compte import FRAIS
from trade_prediction.config import REFERENCE

NOMS_PLACEMENTS = {
    "IWDA.AS": "ETF monde",
    "IEGA.AS": "Obligations d'État",
    "4GLD.DE": "Or",
}


def lire_couts(compte):
    premier_achat = {REFERENCE: compte["Verse"] - compte["Especes"]}
    return dict(compte.get("Couts", premier_achat))


def enregistrer_achats(compte, achats, prix):
    couts = lire_couts(compte)

    for symbole, quantite in achats.items():
        cout = quantite * prix[symbole] * (1 + FRAIS)
        compte["Especes"] -= cout
        compte["Actions"][symbole] = compte["Actions"].get(symbole, 0) + quantite
        couts[symbole] = couts.get(symbole, 0) + cout

    compte["Couts"] = couts


def mesurer_placement(symbole, parts, investi, prix):
    valeur = parts * prix
    return {
        "nom": NOMS_PLACEMENTS.get(symbole, symbole),
        "parts": parts,
        "investi": round(investi, 2),
        "valeur": round(valeur, 2),
        "gain": round(valeur - investi, 2),
        "gain_pourcent": round((valeur / investi - 1) * 100, 2),
    }


def mesurer_placements(compte, prix):
    couts = lire_couts(compte)
    return [
        mesurer_placement(symbole, parts, couts[symbole], prix[symbole])
        for symbole, parts in compte["Actions"].items()
        if parts > 0
    ]