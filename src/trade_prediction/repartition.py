from trade_prediction.compte import FRAIS, calculer_valeur
from trade_prediction.melange import POIDS


def trouver_plus_en_retard(actions, prix, total, poids):
    retards = {
        symbole: part * total - actions.get(symbole, 0) * prix[symbole]
        for symbole, part in poids.items()
    }
    return max(retards, key=retards.get)


def choisir_achats(compte, prix, poids=POIDS):
    total = calculer_valeur(compte, prix)
    actions, especes, achats = dict(compte["Actions"]), compte["Especes"], {}

    while True:
        symbole = trouver_plus_en_retard(actions, prix, total, poids)
        cout = prix[symbole] * (1 + FRAIS)
        if cout > especes:
            return achats

        especes -= cout
        actions[symbole] = actions.get(symbole, 0) + 1
        achats[symbole] = achats.get(symbole, 0) + 1