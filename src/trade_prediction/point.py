from trade_prediction.config import NOMS
from trade_prediction.investir import MONTANT_MENSUEL, achat_a_faire
from trade_prediction.melange import POIDS
from trade_prediction.messages import ecrire_euros
from trade_prediction.placements import NOMS_PLACEMENTS, mesurer_placements
from trade_prediction.registre import charger_compte
from trade_prediction.repartition import choisir_achats
from trade_prediction.tableau import lire_prix


def rediger_achats_prevus(compte, prix):
    budget = {**compte, "Especes": compte["Especes"] + MONTANT_MENSUEL}
    achats = choisir_achats(budget, prix)
    lignes = [
        f"- {NOMS_PLACEMENTS[symbole]} : {quantite} part(s), "
        f"environ {ecrire_euros(quantite * prix[symbole])}"
        for symbole, quantite in achats.items()
    ]
    return lignes or ["- rien, pas assez d'argent"]


def rediger_action(compte, prix, maintenant):
    if achat_a_faire(compte, maintenant):
        decision = "Achat fictif du mois, dès l'ouverture de la Bourse :"
    else:
        decision = "Rien à acheter, rien à vendre.\nPrévu au début du mois prochain :"
    return [decision, *rediger_achats_prevus(compte, prix)]


def rediger_portefeuille(compte, prix):
    placements = mesurer_placements(compte, prix)
    valeur = compte["Especes"] + sum(placement["valeur"] for placement in placements)
    gain = ecrire_euros(valeur - compte["Verse"], "+")
    versement = ecrire_euros(compte["Verse"])
    return [
        f"{ecrire_euros(valeur)} pour {versement} versés ({gain})",
        *(
            f"- {placement['nom']} : {ecrire_euros(placement['gain'], '+')}"
            for placement in placements
        ),
    ]


def ecrire_titre(symbole, variation):
    return f"{NOMS.get(symbole, symbole)} ({variation:+.1f} %)".replace(".", ",")


def rediger_marche(mouvements):
    variations = mouvements["Variation (%)"]
    premier, dernier = variations.idxmax(), variations.idxmin()
    return [
        f"Titres en hausse : {(variations > 0).sum()} sur {len(variations)}",
        f"Le plus fort : {ecrire_titre(premier, variations[premier])}",
        f"Le plus faible : {ecrire_titre(dernier, variations[dernier])}",
    ]


def rediger_point(mouvements, compte, prix, maintenant):
    lignes = [
        f"TON POINT DU {maintenant:%d/%m}",
        "",
        "À FAIRE AUJOURD'HUI",
        *rediger_action(compte, prix, maintenant),
        "",
        "TON PORTEFEUILLE FICTIF",
        *rediger_portefeuille(compte, prix),
        "",
        "LE MARCHÉ",
        *rediger_marche(mouvements),
    ]
    return "\n".join(lignes)


def preparer_point(mouvements, maintenant):
    prix = lire_prix(POIDS.index)
    return rediger_point(mouvements, charger_compte(), prix, maintenant)