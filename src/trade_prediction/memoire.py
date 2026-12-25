import json
from pathlib import Path

FICHIER = Path("data/alertes.json")
TAILLE_PALIER = 3


def charger_memoire():
    if not FICHIER.exists():
        return {}
    return json.loads(FICHIER.read_text())


def enregistrer_memoire(memoire):
    FICHIER.parent.mkdir(parents=True, exist_ok=True)
    FICHIER.write_text(json.dumps(memoire, indent=2))


def garder_nouvelles(alertes, memoire):
    nouvelles = []

    for symbole, alerte in alertes.iterrows():
        sens = "hausse" if alerte["Ampleur"] > 0 else "baisse"
        cle = f"{symbole} {alerte['Jour']} {sens}"
        palier = int(abs(alerte["Ampleur"]) // TAILLE_PALIER)

        if palier > memoire.get(cle, 0):
            memoire[cle] = palier
            nouvelles.append(symbole)

    return alertes.loc[nouvelles]