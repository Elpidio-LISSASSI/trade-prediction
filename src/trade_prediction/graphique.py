from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import LogFormatter

DOSSIER = Path("data/graphiques")


def tracer_evolution(cours_par_nom, nom_fichier):
    figure, axe = plt.subplots(figsize=(10, 5))

    for nom, cours in cours_par_nom.items():
        valeur = cours["Close"] / cours["Close"].iloc[0] * 100
        axe.plot(valeur, label=nom)

    axe.set_title("Évolution de 100 € investis")
    axe.set_ylabel("Valeur en euros")
    axe.set_yscale("log")
    axe.yaxis.set_major_formatter(LogFormatter())
    axe.yaxis.set_minor_formatter(LogFormatter())
    axe.grid(alpha=0.3)
    axe.legend()

    DOSSIER.mkdir(parents=True, exist_ok=True)
    figure.savefig(DOSSIER / nom_fichier, dpi=150)
    plt.close(figure)
