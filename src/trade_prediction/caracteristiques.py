import pandas as pd


def classer(tableau, dates):
    connu_avant = tableau.resample("ME").last().shift(1)
    connu_avant.index = dates
    return connu_avant.rank(axis=1, pct=True)


def calculer_caracteristiques(prix):
    achats = prix.resample("MS").first()
    suites = achats.shift(-1) / achats - 1
    fins = prix.resample("ME").last()
    rendements = prix.pct_change(fill_method=None)

    colonnes = {
        "Elan 1 mois": classer(fins.pct_change(1, fill_method=None), achats.index),
        "Elan 6 mois": classer(fins.pct_change(6, fill_method=None), achats.index),
        "Elan 12 mois": classer(fins.pct_change(12, fill_method=None), achats.index),
        "Volatilite": classer(rendements.rolling(60).std(), achats.index),
        "Ecart (%)": suites.sub(suites.mean(axis=1), axis=0) * 100,
    }

    return pd.concat(
        {nom: tableau.stack() for nom, tableau in colonnes.items()}, axis=1
    ).dropna()


def mesurer_liens(tableau):
    annees = tableau.index.get_level_values(0).year
    liens = tableau.groupby(annees).corr(method="spearman")["Ecart (%)"]
    return liens.unstack(0).drop("Ecart (%)")