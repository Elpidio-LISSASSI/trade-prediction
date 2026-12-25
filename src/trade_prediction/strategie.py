# strategie.py
def calculer_positions(cours, duree=200):
    moyenne = cours["Close"].rolling(duree).mean()
    signal = cours["Close"] > moyenne

    return signal.shift(1, fill_value=False)