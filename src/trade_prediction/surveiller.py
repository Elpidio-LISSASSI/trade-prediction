from trade_prediction.alertes import mesurer_mouvements, trouver_alertes
from trade_prediction.donnees import charger_cours_en_euros
from trade_prediction.envoi import envoyer_message
from trade_prediction.messages import rediger_message


def main():
    cours = charger_cours_en_euros()
    alertes = trouver_alertes(mesurer_mouvements(cours))
    envoyer_message(rediger_message(alertes))

def rediger_prix(symbole, mouvement):
    nom = NOMS.get(symbole, symbole)
    devise = "€" if "." in symbole or symbole.endswith("-EUR") else "$"
    prix = mouvement["Prix"]
    variation = mouvement["Variation (%)"]
    return f"{nom} : {prix:.2f} {devise} ({variation:+.1f} %) le {mouvement['Heure']}"


def rediger_alertes(alertes):
    lignes = ["MOUVEMENT INHABITUEL"]

    for symbole, alerte in alertes.iterrows():
        ampleur = abs(alerte["Ampleur"])
        lignes.append(f"{rediger_prix(symbole, alerte)}, {ampleur:.0f} fois l'habitude")

    return "\n".join(lignes)


def rediger_bilan(mouvements):
    classement = mouvements.sort_values("Variation (%)", ascending=False)
    lignes = [rediger_prix(symbole, ligne) for symbole, ligne in classement.iterrows()]
    conseil = "Conseil : aucun signal d'achat validé pour l'instant."
    return "\n".join(["BILAN DU JOUR", *lignes, "", conseil])


if __name__ == "__main__":
    main()