from datetime import datetime

from trade_prediction.bilan import FUSEAU, bilan_a_envoyer, noter_bilan


def creer_heure(jour, heure):
    return datetime(2026, 12, jour, heure, tzinfo=FUSEAU)


def test_le_bilan_part_une_seule_fois_par_jour():
    memoire = {}

    assert bilan_a_envoyer(memoire, creer_heure(26, 8))
    noter_bilan(memoire, creer_heure(26, 8))

    assert not bilan_a_envoyer(memoire, creer_heure(26, 14))
    assert bilan_a_envoyer(memoire, creer_heure(27, 8))


def test_le_bilan_attend_le_matin():
    assert not bilan_a_envoyer({}, creer_heure(26, 3))