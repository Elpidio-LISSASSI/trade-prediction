# Import des bibliothèques
import yfinance as yf

def telecharger_cours(symbole, periode):
    cours = yf.Ticker(symbole).history(period=periode)

    if cours.empty:
        raise ValueError(f"Aucun cours reçu pour {symbole}")

    return cours