from datetime import datetime

import pandas as pd

from trade_prediction.messages import rediger_alertes
from trade_prediction.point import rediger_point

COMPTE = {"Verse": 200, "Especes": 67.82, "Actions": {"IWDA.AS": 1}, "Mois": "2026-12"}
PRIX = {"IWDA.AS": 132.60, "IEGA.AS": 106.37, "4GLD.DE": 106.99}
MOUVEMENTS = pd.DataFrame({"Variation (%)": [2.0, -2.4]}, index=["ETH-EUR", "NFLX"])


def test_le_point_annonce_les_prochains_achats():
    point = rediger_point(MOUVEMENTS, COMPTE, PRIX, datetime(2026, 12, 31, 8))

    assert "Rien à acheter, rien à vendre." in point
    assert "- Obligations d'État : 1 part(s), environ 106,37 €" in point
    assert "200,42 € pour 200,00 € versés (+0,42 €)" in point
    assert "Le plus faible : Netflix (-2,4 %)" in point


def test_le_point_annonce_l_achat_du_mois():
    point = rediger_point(MOUVEMENTS, COMPTE, PRIX, datetime(2027, 1, 4, 8))

    assert "Achat fictif du mois, dès l'ouverture de la Bourse :" in point
    assert COMPTE["Especes"] == 67.82


def test_l_alerte_dit_quoi_faire():
    alertes = pd.DataFrame(
        {"Prix": [47241.97], "Variation (%)": [-4.5], "Ampleur": [-3.0]},
        index=["BTC-EUR"],
    )

    message = rediger_alertes(alertes)

    assert "Bitcoin : baisse de 4,5 %, 3 fois plus que d'habitude" in message
    assert "À FAIRE : rien." in message
    