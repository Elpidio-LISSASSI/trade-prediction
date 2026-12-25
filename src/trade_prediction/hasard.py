import numpy as np


def simuler_au_hasard(tableau, dates, nombre, essais=1000):
    generateur = np.random.default_rng(0)
    rendements = tableau.loc[dates].pct_change().iloc[1:].to_numpy()
    variations = []

    for _ in range(essais):
        gains = [
            1 + generateur.choice(mois, nombre, replace=False).mean()
            for mois in rendements
        ]
        variations.append((np.prod(gains) - 1) * 100)

    return np.array(variations)