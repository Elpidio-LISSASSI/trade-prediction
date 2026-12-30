import json
from pathlib import Path

FICHIER = Path("data/historique.json")


def charger_historique(fichier=FICHIER):
    if not fichier.exists():
        return {}
    return json.loads(fichier.read_text())


def enregistrer_historique(historique, fichier=FICHIER):
    fichier.parent.mkdir(parents=True, exist_ok=True)
    brouillon = fichier.with_suffix(".tmp")
    brouillon.write_text(json.dumps(historique, indent=2))
    brouillon.replace(fichier)


def noter_valeur(jour, valeur, verse, fichier=FICHIER):
    historique = charger_historique(fichier)
    historique[str(jour)] = {"valeur": valeur, "verse": verse}
    enregistrer_historique(historique, fichier)
    return historique