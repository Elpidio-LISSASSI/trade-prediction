from itertools import pairwise

import pandas as pd

from trade_prediction.momentum import classer_par_elan


def lister_fins_de_mois(tableau, debut, fin):
    jours = tableau[debut:fin].index.to_series()
    return jours.groupby(jours.dt.to_period("M")).last().tolist()


def calculer_couts(anciennes, choisies, frais):
    nouvelles = set(choisies) - set(anciennes)
    part_changee = len(nouvelles) / len(choisies)
    return 2 * part_changee * frais / 100


def simuler_portefeuille(tableau, dates, nombre, frais=0.1):
    valeurs = {dates[0]: 100}
    anciennes = []

    for achat, vente in pairwise(dates):
        choisies = classer_par_elan(tableau, achat).index[:nombre]
        gains = tableau.loc[vente, choisies] / tableau.loc[achat, choisies]
        couts = calculer_couts(anciennes, choisies, frais)
        valeurs[vente] = valeurs[achat] * gains.mean() * (1 - couts)
        anciennes = choisies

    return pd.Series(valeurs).to_frame("Close")