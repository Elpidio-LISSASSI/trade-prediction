# fonction pour calculer la variation du cours sur une période donnée


def calculer_variation(cours):
    premier = cours["Close"].iloc[0]
    dernier = cours["Close"].iloc[-1]
    return (dernier / premier - 1) * 100


def calculer_perte_maximale(cours):
    plus_haut = cours["Close"].cummax()
    baisse = cours["Close"] / plus_haut - 1
    return baisse.min() * 100
