import pandas as pd

from trade_prediction.melange import (
    MONDE,
    POIDS,
    charger_prix,
    est_retenu,
    mesurer,
    simuler,
)

DEBUT = "2022"
SANS_OR = pd.Series({"IWDA.AS": 0.75, "IEGA.AS": 0.25})


def main():
    prix = charger_prix(POIDS.index)[DEBUT:]
    melange, monde, sans_or = (
        mesurer(simuler(prix, poids)) for poids in (POIDS, MONDE, SANS_OR)
    )

    tableau = {"Mélange": melange, "ETF monde": monde, "Sans or (info)": sans_or}
    print(pd.DataFrame(tableau).round(2))
    print(f"Verdict : {'RETENU' if est_retenu(melange, monde) else 'ÉCARTÉ'}")


if __name__ == "__main__":
    main()