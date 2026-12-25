# appel de la fonction trade_prediction.collecte.telecharger_cours et de la fonction trade_prediction.analyse.calculer_variation
from trade_prediction.collecte import telecharger_cours
from trade_prediction.analyse import calculer_variation

# fonction principale
def main():
    symboles = ["MC.PA", "AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META", "NFLX", "BABA"]
    variations = {}

    for symbole in symboles:
        cours = telecharger_cours(symbole, "5d")
        variations[symbole] = calculer_variation(cours)

    classement = sorted(variations, key=variations.get, reverse=True)

    for symbole in classement:
        print(f"{symbole} : {variations[symbole]:+.2f} %")

if __name__ == "__main__":
    main()