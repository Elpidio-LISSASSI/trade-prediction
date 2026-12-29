from datetime import datetime

import pandas as pd

from trade_prediction.bilan import FUSEAU
from trade_prediction.compte import ouvrir_compte
from trade_prediction.investir import achat_a_faire, acheter_du_mois, suivre_conseil


def test_on_achete_une_seule_fois_par_mois():
    compte = ouvrir_compte()
    fin_decembre = datetime(2026, 12, 28, tzinfo=FUSEAU)
    debut_janvier = datetime(2027, 1, 4, tzinfo=FUSEAU)

    assert achat_a_faire(compte, fin_decembre)
    assert acheter_du_mois(compte, 80, fin_decembre) == 2

    assert not achat_a_faire(compte, fin_decembre)
    assert achat_a_faire(compte, debut_janvier)


def test_l_achat_suit_exactement_le_conseil():
    compte = {"Verse": 200, "Especes": 67.82, "Actions": {"IWDA.AS": 1}}
    cours = pd.DataFrame({"Close": [100.0] * 260})
    janvier = datetime(2027, 1, 4, tzinfo=FUSEAU)

    message = suivre_conseil(compte, cours, 130, janvier)

    assert "Acheter : 2 part(s)" in message
    assert "achetées : 2 à 130.00 €" in message
    assert compte["Actions"]["IWDA.AS"] == 3