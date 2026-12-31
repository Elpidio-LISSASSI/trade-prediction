from trade_prediction.config import NOMS
from trade_prediction.placements import NOMS_PLACEMENTS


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

def trouver_devise(symbole):
    return "€" if "." in symbole or symbole.endswith("-EUR") else "$"


def rediger_prix(symbole, mouvement):
    nom = NOMS.get(symbole, symbole)
    devise = trouver_devise(symbole)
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
    conseil = "Conseil : un achat d'ETF monde par mois, rien d'autre pour l'instant."
    return "\n".join(["BILAN DU JOUR", *lignes, "", conseil])


def ecrire_euros(montant, signe=""):
    return f"{montant:{signe}.2f} €".replace(".", ",")


def rediger_achats(achats, prix, compte, placements):
    ordres = [
        f"- {NOMS_PLACEMENTS[symbole]} : {quantite} part(s) à {ecrire_euros(prix[symbole])}"
        for symbole, quantite in achats.items()
    ]
    possessions = [
        f"- {placement['nom']} : {ecrire_euros(placement['valeur'])} "
        f"({ecrire_euros(placement['gain'], '+')})"
        for placement in placements
    ]
    valeur = compte["Especes"] + sum(placement["valeur"] for placement in placements)
    gain = ecrire_euros(valeur - compte["Verse"], "+")
    total = f"Total : {ecrire_euros(valeur)} pour {ecrire_euros(compte['Verse'])} versés ({gain})"

    return "\n".join(
        [
            "ACHATS DU MOIS (argent fictif)",
            *(ordres or ["Rien ce mois-ci, pas assez d'argent."]),
            "",
            "Pourquoi : c'est ce qui manquait le plus pour viser",
            "60 % d'actions, 20 % d'obligations et 20 % d'or.",
            "",
            "CE QUE TU POSSÈDES",
            *possessions,
            f"- En attente : {ecrire_euros(compte['Especes'])}",
            "",
            total,
        ]
    )