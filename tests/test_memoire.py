import pandas as pd

from trade_prediction.memoire import garder_nouvelles


def creer_alerte(ampleur, jour="2026-11-23"):
    return pd.DataFrame({"Jour": [jour], "Ampleur": [ampleur]}, index=["NVDA"])


def test_une_alerte_n_est_envoyee_qu_une_fois():
    memoire = {}

    assert len(garder_nouvelles(creer_alerte(4), memoire)) == 1
    assert len(garder_nouvelles(creer_alerte(5), memoire)) == 0


def test_un_mouvement_qui_s_aggrave_est_signale():
    memoire = {}
    garder_nouvelles(creer_alerte(4), memoire)

    assert len(garder_nouvelles(creer_alerte(7), memoire)) == 1


def test_un_nouveau_jour_repart_de_zero():
    memoire = {}
    garder_nouvelles(creer_alerte(4), memoire)

    assert len(garder_nouvelles(creer_alerte(4, "2026-11-24"), memoire)) == 1