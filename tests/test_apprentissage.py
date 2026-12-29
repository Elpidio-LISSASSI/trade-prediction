import numpy as np
import pandas as pd

from trade_prediction.apprentissage import INFORMATIONS, mesurer_modele


def creer_tableau(force):
    mois = pd.date_range("2018-01-01", periods=30, freq="MS")
    entreprises = [f"E{numero}" for numero in range(100)]
    index = pd.MultiIndex.from_product([mois, entreprises])

    generateur = np.random.default_rng(seed=0)
    tableau = pd.DataFrame(
        generateur.random((len(index), 4)), index=index, columns=INFORMATIONS
    )
    bruit = generateur.normal(0, 5, len(index))
    tableau["Ecart (%)"] = force * (tableau["Elan 6 mois"] - 0.5) + bruit
    return tableau


def test_le_modele_trouve_un_lien_qui_existe():
    ecarts = mesurer_modele(creer_tableau(force=10), nombre=10)

    assert len(ecarts) == 5
    assert ecarts.mean() > 2


def test_le_dernier_mois_n_influence_pas_les_precedents():
    tableau = creer_tableau(force=10)
    dernier = tableau.index.get_level_values(0).max()
    autre_futur = tableau.copy()
    autre_futur.loc[dernier, "Ecart (%)"] = 1000

    avant = mesurer_modele(tableau, nombre=10).iloc[:-1]
    apres = mesurer_modele(autre_futur, nombre=10).iloc[:-1]

    pd.testing.assert_series_equal(avant, apres)