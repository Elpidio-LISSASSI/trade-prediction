import pandas as pd


def rassembler_cours(cours_par_symbole):
    colonnes = {symbole: cours["Close"] for symbole, cours in cours_par_symbole.items()}
    return pd.DataFrame(colonnes).ffill()


def classer_par_elan(tableau, date, mois=12):
    date = pd.Timestamp(date)
    prix_final = tableau.asof(date)
    prix_initial = tableau.asof(date - pd.DateOffset(months=mois))
    return ((prix_final / prix_initial - 1) * 100).sort_values(ascending=False)