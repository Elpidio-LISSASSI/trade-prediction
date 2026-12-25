# appel de la fonction trade_prediction.collecte.telecharger_cours pour récupérer les cours
from trade_prediction.collecte import telecharger_cours


def main():
    cours = telecharger_cours("MC.PA", "5d")
    print(cours)


if __name__ == "__main__":
    main()