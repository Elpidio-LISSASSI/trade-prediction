FRAIS = 0.001


def ouvrir_compte():
    return {"Verse": 0, "Especes": 0, "Actions": {}}


def verser(compte, montant):
    compte["Verse"] += montant
    compte["Especes"] += montant


def acheter(compte, symbole, prix):
    prix_avec_frais = prix * (1 + FRAIS)
    quantite = int(compte["Especes"] // prix_avec_frais)

    compte["Especes"] -= quantite * prix_avec_frais
    compte["Actions"][symbole] = compte["Actions"].get(symbole, 0) + quantite
    return quantite


def calculer_valeur(compte, prix):
    actions = sum(
        nombre * prix[symbole] for symbole, nombre in compte["Actions"].items()
    )
    return compte["Especes"] + actions