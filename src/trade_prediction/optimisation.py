from trade_prediction.analyse import calculer_variation
from trade_prediction.backtest import simuler_strategie
from trade_prediction.strategie import calculer_positions


def comparer_durees(cours, durees, debut, fin):
    resultats = {}

    for duree in durees:
        positions = calculer_positions(cours, duree)
        valeur = simuler_strategie(cours[debut:fin], positions[debut:fin])
        resultats[duree] = round(float(calculer_variation(valeur)), 2)

    return resultats