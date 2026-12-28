import pandas as pd

from trade_prediction.config import PERIODE
from trade_prediction.moisson import JOUR, est_complet
from trade_prediction.preuves import comparer_au_marche, etudier_suites, tirer_au_hasard
from trade_prediction.resultats import ajouter_surprises, obtenir_surprises
from trade_prediction.stockage import charger_cours
from trade_prediction.univers import charger_sp500

DEBUT_EXIGE = pd.Timestamp("2017-10-01")
SURPRISE_MINIMUM = 5


def rassembler_suites(symboles, debut, fin):
    tableaux = []

    for symbole in symboles:
        cours = charger_cours(symbole, PERIODE)
        if cours.index.min() < DEBUT_EXIGE:
            suites = etudier_suites(cours[:fin])[debut:]
            tableaux.append(ajouter_surprises(suites, obtenir_surprises(symbole)))

    print(len(tableaux), "entreprises gardées")
    return comparer_au_marche(pd.concat(tableaux))


def examiner(debut, fin):
    symboles = [symbole for symbole in charger_sp500(JOUR) if est_complet(symbole)]
    suites = rassembler_suites(symboles, debut, fin)

    bonnes = suites.loc[suites["Surprise(%)"] >= SURPRISE_MINIMUM, "Ecart (%)"]
    hasard = tirer_au_hasard(suites["Ecart (%)"], len(bonnes))

    print(bonnes.groupby(bonnes.index.year).agg(["count", "mean"]).round(2))
    print("Cas :", len(bonnes))
    print("Ecart :", round(bonnes.mean(), 2))
    print("Seuil a battre :", round(hasard.quantile(0.95), 2))
    print("Tirages battus :", round((hasard < bonnes.mean()).mean() * 100, 1), "%")


if __name__ == "__main__":
    examiner("2018", "2021")