def compter_ordres(positions):
    return positions.astype(int).diff().abs().fillna(0)


def simuler_strategie(cours, positions, frais=0.1):
    rendements = cours["Close"].pct_change().fillna(0)
    couts = compter_ordres(positions) * frais / 100
    valeur = (1 + rendements * positions - couts).cumprod() * 100
    return valeur.to_frame("Close")