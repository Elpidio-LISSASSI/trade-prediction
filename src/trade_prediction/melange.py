import pandas as pd

from trade_prediction.collecte import obtenir_cours
from trade_prediction.compte import FRAIS
from trade_prediction.config import PERIODE

POIDS = pd.Series({"IWDA.AS": 0.6, "IEGA.AS": 0.2, "4GLD.DE": 0.2})
MONDE = pd.Series({"IWDA.AS": 1.0})
DEBUT, FIN = "2018", "2021"
JOURS_PAR_AN = 252
CHUTE_MAXIMALE = 0.75


def charger_prix(symboles):
    prix = {symbole: obtenir_cours(symbole, PERIODE)["Close"] for symbole in symboles}
    return pd.DataFrame(prix).dropna()


def reequilibrer(montants, poids):
    cible = montants.sum() * poids
    frais = (cible - montants).abs().sum() * FRAIS
    return cible - frais * poids


def simuler(prix, poids):
    rendements = prix[poids.index].pct_change().dropna()
    montants, mois, valeurs = 100 * poids, rendements.index[0].month, []

    for jour, rendement in rendements.iterrows():
        if jour.month != mois:
            montants, mois = reequilibrer(montants, poids), jour.month
        montants = montants * (1 + rendement)
        valeurs.append(montants.sum())

    return pd.Series(valeurs, index=rendements.index)


def mesurer(valeurs):
    rendements = valeurs.pct_change().dropna()
    risque = rendements.std() * JOURS_PAR_AN**0.5 * 100
    annees = len(rendements) / JOURS_PAR_AN
    gain = ((valeurs.iloc[-1] / valeurs.iloc[0]) ** (1 / annees) - 1) * 100

    return {
        "Gain par an (%)": gain,
        "Risque (%)": risque,
        "Pire chute (%)": (valeurs / valeurs.cummax() - 1).min() * 100,
        "Gain par unité de risque": gain / risque,
    }


def est_retenu(melange, monde):
    chute, efficacite = "Pire chute (%)", "Gain par unité de risque"
    moins_profond = melange[chute] >= monde[chute] * CHUTE_MAXIMALE
    return moins_profond and melange[efficacite] > monde[efficacite]


def main():
    prix = charger_prix(POIDS.index)[DEBUT:FIN]
    melange, monde = mesurer(simuler(prix, POIDS)), mesurer(simuler(prix, MONDE))

    print(pd.DataFrame({"Mélange": melange, "ETF monde": monde}).round(2))
    print(f"Verdict : {'RETENU' if est_retenu(melange, monde) else 'ÉCARTÉ'}")


if __name__ == "__main__":
    main()