import json
from pathlib import Path

from trade_prediction.compte import ouvrir_compte

FICHIER = Path("data/compte.json")


def charger_compte(fichier=FICHIER):
    if not fichier.exists():
        return ouvrir_compte()
    return json.loads(fichier.read_text())


def enregistrer_compte(compte, fichier=FICHIER):
    fichier.parent.mkdir(parents=True, exist_ok=True)
    brouillon = fichier.with_suffix(".tmp")
    brouillon.write_text(json.dumps(compte, indent=2))
    brouillon.replace(fichier)