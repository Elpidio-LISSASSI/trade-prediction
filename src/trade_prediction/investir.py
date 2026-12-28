from datetime import timedelta

from trade_prediction.bilan import lire_heure
from trade_prediction.compte import acheter, calculer_valeur, verser
from trade_prediction.config import REFERENCE
from trade_prediction.direct import lire_dernier_prix
from trade_prediction.envoi import envoyer_message
from trade_prediction.messages import rediger_achat
from trade_prediction.registre import charger_compte, enregistrer_compte

MONTANT_MENSUEL = 200
AGE_MAXIMUM = timedelta(minutes=30)


def achat_a_faire(compte, maintenant):
    return compte.get("Mois") != maintenant.strftime("%Y-%m")


def acheter_du_mois(compte, prix, maintenant):
    verser(compte, MONTANT_MENSUEL)
    quantite = acheter(compte, REFERENCE, prix)
    compte["Mois"] = maintenant.strftime("%Y-%m")
    return quantite


def investir():
    compte = charger_compte()
    maintenant = lire_heure()

    if not achat_a_faire(compte, maintenant):
        return

    prix, heure = lire_dernier_prix(REFERENCE)
    if maintenant - heure > AGE_MAXIMUM:
        return

    quantite = acheter_du_mois(compte, prix, maintenant)
    enregistrer_compte(compte)

    valeur = calculer_valeur(compte, {REFERENCE: prix})
    envoyer_message(rediger_achat(compte, quantite, prix, valeur))