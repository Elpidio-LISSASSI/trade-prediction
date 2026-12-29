# Import des bibliothèques
import yfinance as yf

from trade_prediction.essais import reessayer
from trade_prediction.stockage import charger_cours, enregistrer_cours, est_a_jour


def telecharger_cours(symbole, periode):
    cours = yf.Ticker(symbole).history(period=periode)
    cours = cours.dropna(subset=["Close"])

    if cours.empty:
        raise ValueError(f"Aucun cours reçu pour {symbole}")

    cours.index = cours.index.tz_localize(None).normalize()
    return cours


def obtenir_cours(symbole, periode):
    if est_a_jour(symbole, periode):
        return charger_cours(symbole, periode)

    cours = reessayer(lambda: telecharger_cours(symbole, periode))
    enregistrer_cours(symbole, periode, cours)
    
    return cours