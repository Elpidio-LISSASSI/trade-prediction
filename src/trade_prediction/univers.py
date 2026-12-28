import pandas as pd

VERSION = "6dbde3d1160add8a45ce407d226929854229f8c9"
SOURCE = f"https://raw.githubusercontent.com/fja05680/sp500/{VERSION}"
FICHIER_MEMBRES = f"{SOURCE}/S%26P%20500%20Historical%20Components.csv"
FICHIER_CHANGEMENTS = f"{SOURCE}/inputs/sp500_changes.csv"


def lister_membres(historique, jour):
    passes = historique[historique["date"] <= jour]
    return passes.iloc[-1]["tickers"].split(",")


def suivre_renommages(symboles, changements, jour):
    renommages = changements[
        (changements["reason"] == "rename")
        & (changements["action"] == "remove")
        & (changements["date"] > jour)
    ].sort_values("date")

    actuels = list(symboles)
    for ancien, nouveau in zip(
        renommages["ticker"], renommages["related"], strict=True
    ):
        actuels = [nouveau if symbole == ancien else symbole for symbole in actuels]

    return actuels


def charger_sp500(jour):
    membres = lister_membres(pd.read_csv(FICHIER_MEMBRES), jour)
    actuels = suivre_renommages(membres, pd.read_csv(FICHIER_CHANGEMENTS), jour)
    return sorted({symbole.replace(".", "-") for symbole in actuels})