from datetime import datetime, timedelta

from trade_prediction.bilan import FUSEAU
from trade_prediction.investir import achat_a_faire, acheter_du_mois, bourse_ouverte
from trade_prediction.messages import rediger_achats
from trade_prediction.placements import mesurer_placements

LUNDI = datetime(2027, 1, 4, 10, tzinfo=FUSEAU)
PRIX = {"IWDA.AS": 132.66, "IEGA.AS": 118.0, "4GLD.DE": 125.0}


def ouvrir():
    return {
        "Verse": 200,
        "Especes": 67.82,
        "Actions": {"IWDA.AS": 1},
        "Mois": "2026-12",
    }


def test_on_achete_une_seule_fois_par_mois():
    compte = ouvrir()

    assert achat_a_faire(compte, LUNDI)
    assert acheter_du_mois(compte, PRIX, LUNDI) == {"IWDA.AS": 1, "IEGA.AS": 1}
    assert not achat_a_faire(compte, LUNDI)


def test_on_attend_que_les_trois_prix_soient_du_jour():
    heures = dict.fromkeys(PRIX, LUNDI)

    assert bourse_ouverte(heures, LUNDI)
    assert not bourse_ouverte(heures | {"IEGA.AS": LUNDI - timedelta(days=3)}, LUNDI)


def test_le_message_dit_quoi_acheter_et_ce_que_ca_rapporte():
    compte = ouvrir()
    achats = acheter_du_mois(compte, PRIX, LUNDI)
    message = rediger_achats(achats, PRIX, compte, mesurer_placements(compte, PRIX))

    assert "- Obligations d'État : 1 part(s) à 118,00 €" in message
    assert "Total : 400,23 € pour 400,00 € versés (+0,23 €)" in message