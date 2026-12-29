import pandas as pd

from trade_prediction.compte import FRAIS
from trade_prediction.config import PERIODE
from trade_prediction.examen import DEBUT_EXIGE
from trade_prediction.moisson import JOUR, est_complet
from trade_prediction.preuves import tirer_au_hasard
from trade_prediction.stockage import charger_cours
from trade_prediction.univers import charger_sp500


def rassembler_prix(symboles):
    prix = {symbole: charger_cours(symbole, PERIODE)["Close"] for symbole in symboles}
    return pd.DataFrame(
        {nom: cours for nom, cours in prix.items() if cours.index.min() < DEBUT_EXIGE}
    )


def mesurer_ecarts(prix, nombre=50, mois=12):
    achats = prix.resample("MS").first()
    suites = achats.shift(-1) / achats - 1

    elans = prix.resample("ME").last().pct_change(mois, fill_method=None).shift(1)
    elans.index = achats.index

    ecarts = {}
    anciennes = set()
    for date in achats.index:
        elan = elans.loc[date].dropna()
        suite = suites.loc[date].dropna()
        if elan.empty or suite.empty:
            continue

        choisies = set(elan.nlargest(nombre).index)
        frais = len(choisies - anciennes) / nombre * 2 * FRAIS
        ecarts[date] = (
            suite[suite.index.isin(choisies)].mean() - suite.mean() - frais
        ) * 100
        anciennes = choisies

    return pd.Series(ecarts)


def examiner_momentum(debut, fin):
    symboles = [symbole for symbole in charger_sp500(JOUR) if est_complet(symbole)]
    prix = rassembler_prix(symboles)[:fin]
    ecarts = mesurer_ecarts(prix)[debut:]
    moyennes = tirer_au_hasard(ecarts, len(ecarts))

    print(prix.shape[1], "entreprises,", len(ecarts), "mois")
    print(ecarts.groupby(ecarts.index.year).agg(["count", "mean"]).round(2))
    print("Ecart par mois, frais compris :", round(ecarts.mean(), 2))
    print("Tirages positifs :", round((moyennes > 0).mean() * 100, 1), "%")


if __name__ == "__main__":
    examiner_momentum("2018", "2021")