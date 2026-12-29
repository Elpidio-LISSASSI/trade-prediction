from trade_prediction.analyse import calculer_perte_maximale
from trade_prediction.compte import FRAIS

JOURS_PAR_AN = 252


def mesurer_annees(cours):
    prix = cours["Close"]
    return ((prix / prix.shift(JOURS_PAR_AN) - 1) * 100).dropna()


def preparer_conseil(cours, prix, budget):
    gains = mesurer_annees(cours)

    return {
        "Parts": int(budget // (prix * (1 + FRAIS))),
        "Prix": prix,
        "Budget": budget,
        "Annees gagnantes (%)": (gains > 0).mean() * 100,
        "Annee typique (%)": gains.median(),
        "Pire annee (%)": gains.min(),
        "Pire baisse (%)": calculer_perte_maximale(cours),
    }