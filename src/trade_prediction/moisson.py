import time

from trade_prediction.collecte import telecharger_cours
from trade_prediction.config import PERIODE
from trade_prediction.resultats import DOSSIER, obtenir_surprises
from trade_prediction.stockage import chemin_cours, enregistrer_cours
from trade_prediction.univers import charger_sp500

JOUR = "2017-12-29"
PAUSE_SECONDES = 1
ECHECS_MAXIMUM = 10


def est_complet(symbole):
    cours = chemin_cours(symbole, PERIODE)
    surprises = DOSSIER / f"{symbole}.parquet"
    return cours.exists() and surprises.exists()


def recuperer(symbole):
    if not chemin_cours(symbole, PERIODE).exists():
        enregistrer_cours(symbole, PERIODE, telecharger_cours(symbole, PERIODE))
    obtenir_surprises(symbole)


def yahoo_repond():
    try:
        telecharger_cours("AAPL", "5d")
    except Exception:  # noqa: BLE001
        return False
    return True


def main():
    symboles = charger_sp500(JOUR)
    a_faire = [symbole for symbole in symboles if not est_complet(symbole)]
    echecs_de_suite = 0

    for numero, symbole in enumerate(a_faire, start=1):
        try:
            recuperer(symbole)
            echecs_de_suite = 0
            print(f"{numero}/{len(a_faire)} {symbole} ok", flush=True)
        except Exception as erreur:  # noqa: BLE001
            echecs_de_suite += 1
            print(f"{numero}/{len(a_faire)} {symbole} ECHEC : {erreur}", flush=True)

        if echecs_de_suite == ECHECS_MAXIMUM:
            if not yahoo_repond():
                print("Yahoo ne répond plus : relance dans une heure.")
                break
            echecs_de_suite = 0

        time.sleep(PAUSE_SECONDES)

    absents = [symbole for symbole in symboles if not est_complet(symbole)]
    print(f"Complets : {len(symboles) - len(absents)} sur {len(symboles)}")
    print("Absents :", ", ".join(absents))


if __name__ == "__main__":
    main()