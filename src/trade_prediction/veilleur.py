import logging
import time

import pandas as pd

from trade_prediction.alertes import trouver_alertes
from trade_prediction.bilan import bilan_a_envoyer, lire_heure, noter_bilan
from trade_prediction.config import NOMS_PLACEMENTS, SYMBOLES, SYMBOLES_CRYPTO
from trade_prediction.direct import mesurer_mouvement_direct
from trade_prediction.envoi import envoyer_message
from trade_prediction.investir import investir
from trade_prediction.memoire import (
    charger_memoire,
    enregistrer_memoire,
    garder_nouvelles,
)
from trade_prediction.messages import rediger_alertes
from trade_prediction.point import preparer_point
from trade_prediction.tableau import publier_tableau

PAUSE_SECONDES = 300
AGE_MAXIMUM = 30

journal = logging.getLogger("veilleur")


def mesurer_tout(symboles):
    lignes = {}

    for symbole in symboles:
        try:
            lignes[symbole] = mesurer_mouvement_direct(symbole)
        except Exception as erreur:  # noqa: BLE001
            journal.warning("%s ignoré : %s", symbole, erreur)

    if not lignes:
        raise RuntimeError("Aucun prix reçu")

    return pd.DataFrame.from_dict(lignes, orient="index")


def faire_un_tour():
    mouvements = mesurer_tout([*SYMBOLES, *SYMBOLES_CRYPTO, *NOMS_PLACEMENTS])
    frais = mouvements[mouvements["Age (min)"] <= AGE_MAXIMUM]

    memoire = charger_memoire()
    nouvelles = garder_nouvelles(trouver_alertes(frais), memoire)

    if not nouvelles.empty:
        envoyer_message(rediger_alertes(nouvelles))
        enregistrer_memoire(memoire)

    maintenant = lire_heure()
    if bilan_a_envoyer(memoire, maintenant):
        envoyer_message(preparer_point(mouvements, maintenant))
        noter_bilan(memoire, maintenant)
        enregistrer_memoire(memoire)

    journal.info("%d prix récents, %d nouvelles alertes", len(frais), len(nouvelles))
    investir()
    publier_tableau(mouvements)


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    envoyer_message("Surveillance démarrée.")

    while True:
        try:
            faire_un_tour()
        except Exception:  # noqa: BLE001
            journal.exception("Tour raté, nouvel essai au prochain passage")
        time.sleep(PAUSE_SECONDES)


if __name__ == "__main__":
    main()