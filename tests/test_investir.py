from datetime import datetime

from trade_prediction.bilan import FUSEAU
from trade_prediction.compte import ouvrir_compte
from trade_prediction.investir import achat_a_faire, acheter_du_mois


def test_on_achete_une_seule_fois_par_mois():
    compte = ouvrir_compte()
    fin_decembre = datetime(2026, 12, 28, tzinfo=FUSEAU)
    debut_janvier = datetime(2027, 1, 4, tzinfo=FUSEAU)

    assert achat_a_faire(compte, fin_decembre)
    assert acheter_du_mois(compte, 80, fin_decembre) == 2

    assert not achat_a_faire(compte, fin_decembre)
    assert achat_a_faire(compte, debut_janvier)