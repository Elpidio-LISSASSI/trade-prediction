from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import PERIODE, REFERENCE, SYMBOLES
from trade_prediction.controle import mesurer_plus_long_trou, trouver_sauts


def main():
    for symbole in [*SYMBOLES, REFERENCE]:
        cours = obtenir_cours(symbole, PERIODE)
        sauts = trouver_sauts(cours)
        trou = mesurer_plus_long_trou(cours)
        print(
            f"{symbole:<10} {len(cours):>5} jours {len(sauts):>3} sauts, trou max : {trou} jours"
        )


if __name__ == "__main__":
    main()
