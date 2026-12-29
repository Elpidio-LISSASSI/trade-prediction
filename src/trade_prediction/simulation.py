import numpy as np
import pandas as pd


def calculer_rendements_mensuels(cours):
    fins_de_mois = cours["Close"].resample("ME").last()
    return fins_de_mois.pct_change().dropna().iloc[:-1]


def simuler_avenirs(rendements, versement, mois=120, tirages=10_000):
    generateur = np.random.default_rng(seed=0)
    avenirs = generateur.choice(rendements, size=(mois, tirages))
    valeurs = np.zeros(tirages)

    for rendements_du_mois in avenirs:
        valeurs = (valeurs + versement) * (1 + rendements_du_mois)

    return pd.Series(valeurs)


def resumer_avenirs(valeurs, verse):
    return {
        "Verse": verse,
        "Mauvais cas": round(valeurs.quantile(0.05)),
        "Cas du milieu": round(valeurs.median()),
        "Bon cas": round(valeurs.quantile(0.95)),
        "Risque de perte (%)": round((valeurs < verse).mean() * 100, 1),
    }