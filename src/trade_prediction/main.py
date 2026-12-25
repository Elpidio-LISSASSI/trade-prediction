# appel de la fonction trade_prediction.collecte.telecharger_cours et de la fonction trade_prediction.analyse.calculer_variation
from trade_prediction.analyse import calculer_perte_maximale, calculer_variation
from trade_prediction.collecte import telecharger_cours
from trade_prediction.config import PERIODE, REFERENCE, SYMBOLES
from trade_prediction.affichage import afficher_entete, afficher_ligne


def main():
    variations = {}
    pertes = {}

    for symbole in SYMBOLES:
        cours = telecharger_cours(symbole, PERIODE)
        variations[symbole] = calculer_variation(cours)
        pertes[symbole] = calculer_perte_maximale(cours)

    classement = sorted(variations, key=variations.get, reverse=True)

    cours_reference = telecharger_cours(REFERENCE, PERIODE)
    reference = calculer_variation(cours_reference)
    perte_reference = calculer_perte_maximale(cours_reference)

    afficher_entete(PERIODE)
    afficher_ligne("ETF monde", reference, 0, perte_reference)

    for symbole in classement:
        ecart = variations[symbole] - reference
        afficher_ligne(symbole, variations[symbole], ecart, pertes[symbole])

if __name__ == "__main__":
    main()