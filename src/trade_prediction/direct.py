import pandas as pd
import yfinance as yf

from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import PERIODE


def lire_dernier_prix(symbole):
    prix = yf.Ticker(symbole).history(period="5d", interval="5m")["Close"].dropna()

    if prix.empty:
        raise ValueError(f"Aucun prix récent pour {symbole}")

    return prix.iloc[-1], prix.index[-1]

def lire_prix(symboles):
    return {symbole: float(lire_dernier_prix(symbole)[0]) for symbole in symboles}


def mesurer_mouvement_direct(symbole, duree=60):
    prix, heure = lire_dernier_prix(symbole)
    age = pd.Timestamp.now(tz="UTC") - heure

    cours = obtenir_cours(symbole, PERIODE)["Close"]
    cours_passes = cours[cours.index.date < heure.date()]
    variation = (prix / cours_passes.iloc[-1] - 1) * 100
    habituel = cours_passes.pct_change().abs().tail(duree).median() * 100

    return {
        "Jour": str(heure.date()),
        "Prix": round(prix, 2),
        "Heure": heure.tz_convert("Europe/Paris").strftime("%d/%m %H:%M"),
        "Age (min)": round(age.total_seconds() / 60),
        "Variation (%)": round(variation, 2),
        "Habituel (%)": round(habituel, 2),
        "Ampleur": round(variation / habituel, 2),
    }