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


def rediger_mouvement(symbole, alerte):
    sens = "hausse" if alerte["Variation (%)"] > 0 else "baisse"
    variation = f"{abs(alerte['Variation (%)']):.1f}".replace(".", ",")
    ampleur = abs(alerte["Ampleur"])
    nom = NOMS.get(symbole, symbole)
    return f"- {nom} : {sens} de {variation} %, {ampleur:.0f} fois plus que d'habitude"


def rediger_alertes(alertes):
    return "\n".join(
        [
            "MOUVEMENT INHABITUEL",
            *(
                rediger_mouvement(symbole, alerte)
                for symbole, alerte in alertes.iterrows()
            ),
            "",
            "À FAIRE : rien.",
            "Dans tes tests, acheter après une forte hausse ou une forte chute",
            "n'a pas donné d'avantage assez net. Ce message t'informe, c'est tout.",
        ]
    )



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