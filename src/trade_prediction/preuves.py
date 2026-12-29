import numpy as np
import pandas as pd


def etudier_suites(cours, jours=20, duree=60):
    prix = cours["Close"]
    rendements = prix.pct_change()
    habituel = rendements.abs().rolling(duree).median().shift(1)

    achat = prix.shift(-1)
    vente = prix.shift(-1 - jours)

    return pd.DataFrame(
        {
            "Ampleur": rendements / habituel,
            "Suite (%)": (vente / achat - 1) * 100,
        }
    ).dropna()


def resumer_suites(suites):
    gains = suites["Suite (%)"]
    return {
        "Cas": len(gains),
        "Gagnants (%)": round((gains > 0).mean() * 100, 1),
        "Moyenne (%)": round(gains.mean(), 2),
    }

def comparer_au_marche(suites):
    marche = suites["Suite (%)"].groupby(level=0).transform("mean")
    return suites.assign(**{"Ecart (%)": suites["Suite (%)"] - marche})


def tirer_au_hasard(ecarts, nombre, tirages=1000):
    generateur = np.random.default_rng(seed=0)
    return pd.Series([generateur.choice(ecarts, nombre).mean() for _ in range(tirages)])