# Conversion des cours en euros


def convertir_en_euros(cours, taux):
    cours = cours.copy()
    taux_du_jour = taux["Close"].reindex(cours.index, method="ffill")
    cours["Close"] = cours["Close"] / taux_du_jour

    return cours
