# appel de la fonction trade_prediction.collecte.telecharger_cours et de la fonction trade_prediction.analyse.calculer_variation
from trade_prediction.affichage import afficher_entete, afficher_ligne
from trade_prediction.analyse import calculer_perte_maximale, calculer_variation
from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import (
    PERIODE,
    REFERENCE,
    SYMBOLES,
    SYMBOLES_DOLLAR,
    TAUX_EURO_DOLLAR,
)
from trade_prediction.conversion import convertir_en_euros
from trade_prediction.export import exporter_resultats


def main():
    variations = {}
    pertes = {}
    taux = obtenir_cours(TAUX_EURO_DOLLAR, "max")

    for symbole in SYMBOLES:
        cours = obtenir_cours(symbole, PERIODE)
        if symbole in SYMBOLES_DOLLAR:
            cours = convertir_en_euros(cours, taux)
        variations[symbole] = calculer_variation(cours)
        pertes[symbole] = calculer_perte_maximale(cours)

    classement = sorted(variations, key=variations.get, reverse=True)

    cours_reference = obtenir_cours(REFERENCE, PERIODE)
    reference = calculer_variation(cours_reference)
    perte_reference = calculer_perte_maximale(cours_reference)

    afficher_entete(PERIODE)
    afficher_ligne("ETF monde", reference, 0, perte_reference)

    for symbole in classement:
        ecart = variations[symbole] - reference
        afficher_ligne(symbole, variations[symbole], ecart, pertes[symbole])

    exporter_resultats(variations, pertes, reference)


if __name__ == "__main__":
    main()
