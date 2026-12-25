from pathlib import Path

import pandas as pd

DOSSIER = Path("data/exports")


def exporter_resultats(variations, pertes, reference):
    tableau = pd.DataFrame({"Variation (%)": variations, "Perte max (%)": pertes})
    tableau["Écart ETF (points)"] = tableau["Variation (%)"] - reference
    tableau = tableau.sort_values("Variation (%)", ascending=False).round(2)

    DOSSIER.mkdir(parents=True, exist_ok=True)
    tableau.to_excel(DOSSIER / "resultats.xlsx", index_label="Action")
