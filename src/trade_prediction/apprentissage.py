import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

from trade_prediction.caracteristiques import calculer_caracteristiques
from trade_prediction.compte import FRAIS
from trade_prediction.examen_momentum import rassembler_prix
from trade_prediction.moisson import JOUR, est_complet
from trade_prediction.preuves import tirer_au_hasard
from trade_prediction.univers import charger_sp500

INFORMATIONS = ["Elan 1 mois", "Elan 6 mois", "Elan 12 mois", "Volatilite"]
MOIS_POUR_APPRENDRE = 24


def creer_modele():
    return HistGradientBoostingRegressor(
        max_depth=3,
        max_iter=100,
        learning_rate=0.05,
        min_samples_leaf=200,
        random_state=0,
    )


def predire(tableau, mois_connus, mois_a_predire):
    connu = tableau.loc[mois_connus]
    modele = creer_modele().fit(connu[INFORMATIONS], connu["Ecart (%)"])

    present = tableau.loc[mois_a_predire]
    return pd.Series(modele.predict(present[INFORMATIONS]), index=present.index)


def mesurer_modele(tableau, nombre=50):
    mois = tableau.index.get_level_values(0).unique().sort_values()
    ecarts = {}
    anciennes = set()

    for numero in range(MOIS_POUR_APPRENDRE + 1, len(mois)):
        mois_connus = mois[: numero - 1]
        notes = predire(tableau, mois_connus, mois[numero])

        choisies = set(notes.nlargest(nombre).index)
        frais = len(choisies - anciennes) / nombre * 2 * FRAIS * 100
        reponses = tableau.loc[mois[numero], "Ecart (%)"]
        ecarts[mois[numero]] = reponses[list(choisies)].mean() - frais
        anciennes = choisies

    return pd.Series(ecarts)


def main():
    symboles = [symbole for symbole in charger_sp500(JOUR) if est_complet(symbole)]
    prix = rassembler_prix(symboles)[:"2021"]
    ecarts = mesurer_modele(calculer_caracteristiques(prix)["2018":])
    moyennes = tirer_au_hasard(ecarts, len(ecarts))

    print(ecarts.groupby(ecarts.index.year).agg(["count", "mean"]).round(2))
    print("Ecart par mois, frais compris :", round(ecarts.mean(), 2))
    print("Tirages positifs :", round((moyennes > 0).mean() * 100, 1), "%")


if __name__ == "__main__":
    main()