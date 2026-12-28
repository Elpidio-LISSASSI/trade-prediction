from pathlib import Path

import pandas as pd
import yfinance as yf

DOSSIER = Path("data/resultats")


def telecharger_surprises(symbole):
    annonces = yf.Ticker(symbole).get_earnings_dates(limit=60)

    if annonces is None or annonces.empty:
        raise ValueError(f"Aucun résultat reçu pour {symbole}")

    annonces.index = annonces.index.tz_localize(None).normalize()
    annonces = annonces[~annonces.index.duplicated()]
    return annonces[["Surprise(%)"]].dropna()


def obtenir_surprises(symbole):
    fichier = DOSSIER / f"{symbole}.parquet"

    if not fichier.exists():
        DOSSIER.mkdir(parents=True, exist_ok=True)
        telecharger_surprises(symbole).to_parquet(fichier)

    return pd.read_parquet(fichier)


def ajouter_surprises(suites, surprises):
    return suites.join(surprises, how="left")