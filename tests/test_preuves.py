import pandas as pd

from trade_prediction.preuves import etudier_suites
from trade_prediction.preuves import comparer_au_marche, etudier_suites
from trade_prediction.preuves import comparer_au_marche, etudier_suites, tirer_au_hasard


def test_l_achat_se_fait_le_lendemain_de_l_alerte():
    prix = [100, 101] * 3 + [50, 60, 66]
    cours = pd.DataFrame({"Close": prix})

    suites = etudier_suites(cours, jours=1, duree=3)

    assert round(suites["Suite (%)"].loc[6], 2) == 10


def test_l_ecart_se_mesure_contre_les_actions_du_meme_jour():
    suites = pd.DataFrame({"Suite (%)": [10, 20, 5, 5]}, index=[1, 1, 2, 2])

    ecarts = comparer_au_marche(suites)["Ecart (%)"]

    assert ecarts.tolist() == [-5, 5, 0, 0]


def test_le_hasard_tourne_autour_de_la_moyenne():
    ecarts = pd.Series([-1, 1] * 500)

    moyennes = tirer_au_hasard(ecarts, nombre=100)

    assert len(moyennes) == 1000
    assert abs(moyennes.mean()) < 0.02