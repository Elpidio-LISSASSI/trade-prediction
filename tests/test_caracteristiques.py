import numpy as np
import pandas as pd

from trade_prediction.caracteristiques import calculer_caracteristiques


def creer_prix():
    jours = pd.bdate_range("2019-01-01", "2020-12-31")
    generateur = np.random.default_rng(seed=0)
    hausses = generateur.normal(0, 0.01, size=(len(jours), 5))
    return pd.DataFrame(100 * np.cumprod(1 + hausses, axis=0), jours, list("ABCDE"))


def test_changer_le_futur_ne_change_pas_ce_qu_on_savait():
    prix = creer_prix()
    autre_futur = prix.copy()
    autre_futur.loc["2020-10-01":, "A"] *= 3

    connues = ["Elan 1 mois", "Elan 6 mois", "Elan 12 mois", "Volatilite"]
    avant = calculer_caracteristiques(prix).loc[:"2020-10-01", connues]
    apres = calculer_caracteristiques(autre_futur).loc[:"2020-10-01", connues]

    pd.testing.assert_frame_equal(avant, apres)