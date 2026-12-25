# appel de la fonction trade_prediction.collecte.telecharger_cours pour récupérer les cours
from trade_prediction.collecte import telecharger_cours

def main():
    symboles = ["MC.PA", "AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META", "NFLX", "BABA"]

    for symbole in symboles:
        cours = telecharger_cours(symbole, "5d")
        print(symbole)
        print(cours)

if __name__ == "__main__":
    main()
