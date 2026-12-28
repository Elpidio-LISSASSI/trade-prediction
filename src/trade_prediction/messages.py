from trade_prediction.config import NOMS

def rediger_ligne(symbole, alerte):
    sens = "monte" if alerte["Variation (%)"] > 0 else "baisse"
    variation = abs(alerte["Variation (%)"])
    ampleur = abs(alerte["Ampleur"])
    return f"{symbole} {sens} de {variation:.1f} % ({ampleur:.0f} fois l'habitude)"

def rediger_message(alertes):
    if alertes.empty:
        return "Aucun mouvement inhabituel."

    lignes = [rediger_ligne(symbole, alerte) for symbole, alerte in alertes.iterrows()]
    return "\n".join(lignes)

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


def rediger_achat(compte, quantite, prix, valeur):
    return "\n".join(
        [
            "PORTEFEUILLE FICTIF",
            f"Parts d'ETF monde achetées : {quantite} à {prix:.2f} €",
            f"Total versé : {compte['Verse']:.2f} €",
            f"Valeur : {valeur:.2f} €, dont {compte['Especes']:.2f} € en attente",
        ]
    )