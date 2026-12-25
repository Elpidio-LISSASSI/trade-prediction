# stockage.pyclear
from datetime import date
from pathlib import Path

import pandas as pd

DOSSIER = Path("data/cours")


def chemin_cours(symbole, periode):
    return DOSSIER / f"{symbole}_{periode}.parquet"


def est_a_jour(symbole, periode):
    chemin = chemin_cours(symbole, periode)
    if not chemin.exists():
        return False
    return date.fromtimestamp(chemin.stat().st_mtime) == date.today()


def enregistrer_cours(symbole, periode, cours):
    DOSSIER.mkdir(parents=True, exist_ok=True)
    cours.to_parquet(chemin_cours(symbole, periode))


def charger_cours(symbole, periode):
    return pd.read_parquet(chemin_cours(symbole, periode))
