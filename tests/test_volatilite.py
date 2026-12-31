import numpy as np
import pandas as pd

from trade_prediction.volatilite import comparer, prevoir_risque

JOURS = pd.bdate_range("2016-01-01", "2022-12-30")


def fabriquer_cours(risques):
    hasard = np.random.default_rng(1).normal(size=len(JOURS))
    return pd.DataFrame({"Close": 100 * np.cumprod(1 + hasard * risques)}, index=JOURS)


def test_le_modele_gagne_quand_le_risque_change():
    phases = np.arange(len(JOURS)) // 120 % 2
    resultat = comparer(fabriquer_cours(np.where(phases, 0.02, 0.005)))

    assert resultat["Amélioration (%)"] > 10


def test_le_modele_ne_gagne_pas_quand_le_risque_est_constant():
    resultat = comparer(fabriquer_cours(0.01))

    assert resultat["Amélioration (%)"] < 0


def test_la_prevision_ignore_le_futur():
    rendements = fabriquer_cours(0.01)["Close"].pct_change().dropna()
    complete = prevoir_risque(rendements)

    assert complete.iloc[500] == prevoir_risque(rendements.iloc[:501]).iloc[-1]