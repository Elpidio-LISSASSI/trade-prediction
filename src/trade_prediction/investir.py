from datetime import timedelta

from trade_prediction.bilan import lire_heure
from trade_prediction.collecte import obtenir_cours
from trade_prediction.compte import acheter, calculer_valeur, verser
from trade_prediction.config import PERIODE, REFERENCE
from trade_prediction.conseils import preparer_conseil
from trade_prediction.direct import lire_dernier_prix
from trade_prediction.envoi import envoyer_fichier, envoyer_message
from trade_prediction.messages import rediger_achat, rediger_conseil
from trade_prediction.registre import FICHIER, charger_compte, enregistrer_compte

MONTANT_MENSUEL = 200
AGE_MAXIMUM = timedelta(minutes=30)


def achat_a_faire(compte, maintenant):
    return compte.get("Mois") != maintenant.strftime("%Y-%m")


def acheter_du_mois(compte, prix, maintenant):
    verser(compte, MONTANT_MENSUEL)
    quantite = acheter(compte, REFERENCE, prix)
    compte["Mois"] = maintenant.strftime("%Y-%m")
    return quantite


def suivre_conseil(compte, cours, prix, maintenant):
    budget = compte["Especes"] + MONTANT_MENSUEL
    conseil = preparer_conseil(cours, prix, budget)

    quantite = acheter_du_mois(compte, prix, maintenant)
    valeur = calculer_valeur(compte, {REFERENCE: prix})

    achat = rediger_achat(compte, quantite, prix, valeur)
    return f"{rediger_conseil(conseil)}\n\n{achat}"


def investir():
    compte = charger_compte()
    maintenant = lire_heure()

    if not achat_a_faire(compte, maintenant):
        return

    prix, heure = lire_dernier_prix(REFERENCE)
    if maintenant - heure > AGE_MAXIMUM:
        return

    cours = obtenir_cours(REFERENCE, PERIODE)
    message = suivre_conseil(compte, cours, prix, maintenant)
    enregistrer_compte(compte)
    envoyer_message(message)
    enregistrer_compte(compte)
    envoyer_message(message)
    envoyer_fichier(FICHIER, "Sauvegarde du compte fictif")