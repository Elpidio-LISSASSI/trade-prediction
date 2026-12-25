from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import PERIODE, SYMBOLES, SYMBOLES_DOLLAR, TAUX_EURO_DOLLAR
from trade_prediction.conversion import convertir_en_euros
from trade_prediction.momentum import rassembler_cours


def charger_tableau_en_euros():
    taux = obtenir_cours(TAUX_EURO_DOLLAR, "max")
    cours_par_symbole = {}

    for symbole in SYMBOLES:
        cours = obtenir_cours(symbole, PERIODE)
        if symbole in SYMBOLES_DOLLAR:
            cours = convertir_en_euros(cours, taux)
        cours_par_symbole[symbole] = cours

    return rassembler_cours(cours_par_symbole)