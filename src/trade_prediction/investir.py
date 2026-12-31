from datetime import timedelta

from trade_prediction.bilan import lire_heure
from trade_prediction.compte import verser
from trade_prediction.config import REFERENCE
from trade_prediction.direct import lire_dernier_prix
from trade_prediction.envoi import envoyer_fichier, envoyer_message
from trade_prediction.melange import POIDS
from trade_prediction.messages import rediger_achats
from trade_prediction.placements import enregistrer_achats, mesurer_placements
from trade_prediction.registre import FICHIER, charger_compte, enregistrer_compte
from trade_prediction.repartition import choisir_achats

MONTANT_MENSUEL = 200
AGE_MAXIMUM = timedelta(minutes=30)


def achat_a_faire(compte, maintenant):
    return compte.get("Mois") != maintenant.strftime("%Y-%m")


def acheter_du_mois(compte, prix, maintenant):
    verser(compte, MONTANT_MENSUEL)
    achats = choisir_achats(compte, prix)
    enregistrer_achats(compte, achats, prix)
    compte["Mois"] = maintenant.strftime("%Y-%m")
    return achats


def bourse_ouverte(heures, maintenant):
    tous_du_jour = all(heure.date() == maintenant.date() for heure in heures.values())
    return tous_du_jour and maintenant - heures[REFERENCE] <= AGE_MAXIMUM


def investir():
    compte = charger_compte()
    maintenant = lire_heure()

    if not achat_a_faire(compte, maintenant):
        return

    releves = {symbole: lire_dernier_prix(symbole) for symbole in POIDS.index}
    prix = {symbole: float(valeur) for symbole, (valeur, _) in releves.items()}
    heures = {symbole: heure for symbole, (_, heure) in releves.items()}
    if not bourse_ouverte(heures, maintenant):
        return

    achats = acheter_du_mois(compte, prix, maintenant)
    enregistrer_compte(compte)
    envoyer_message(
        rediger_achats(achats, prix, compte, mesurer_placements(compte, prix))
    )
    envoyer_fichier(FICHIER, "Sauvegarde du compte fictif")