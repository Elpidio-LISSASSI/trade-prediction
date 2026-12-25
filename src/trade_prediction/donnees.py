from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import PERIODE, SYMBOLES, TAUX_EURO_DOLLAR
from trade_prediction.conversion import convertir_en_euros
from trade_prediction.momentum import rassembler_cours


def est_en_dollars(symbole):
    return "." not in symbole


def charger_cours_en_euros(symboles=SYMBOLES):
    taux = obtenir_cours(TAUX_EURO_DOLLAR, "max")
    cours_par_symbole = {}

    for symbole in symboles:
        cours = obtenir_cours(symbole, PERIODE)
        if est_en_dollars(symbole):
            cours = convertir_en_euros(cours, taux)
        cours_par_symbole[symbole] = cours

    return cours_par_symbole


def charger_tableau_en_euros(symboles=SYMBOLES):
    return rassembler_cours(charger_cours_en_euros(symboles))