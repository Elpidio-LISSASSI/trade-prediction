# appel de la fonction trade_prediction.collecte.telecharger_cours et de la fonction trade_prediction.analyse.calculer_variation
from trade_prediction.collecte import telecharger_cours
from trade_prediction.analyse import calculer_variation
from trade_prediction.config import SYMBOLES, PERIODE, REFERENCE

# fonction principale
def main():
    symboles = SYMBOLES
    variations = {}

    for symbole in symboles:
        cours = telecharger_cours(symbole, PERIODE)
        variations[symbole] = calculer_variation(cours)

    classement = sorted(variations, key=variations.get, reverse=True)
    reference = calculer_variation(telecharger_cours(REFERENCE, PERIODE))

    print(f"Période : {PERIODE}")
    print(f"ETF monde : {reference:+.2f} %")

    for symbole in classement:
        ecart = variations[symbole] - reference
        print(f"{symbole} : {variations[symbole]:+.2f} % (écart : {ecart:+.2f} points)")

if __name__ == "__main__":
    main()