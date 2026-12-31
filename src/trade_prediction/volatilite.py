from trade_prediction.collecte import obtenir_cours
from trade_prediction.config import PERIODE, REFERENCE

DEBUT, FIN = "2018", "2021"
HORIZON = 20
MEMOIRE = 0.94
SEUIL = 10
JOURS_PAR_AN = 252


def annualiser(variance):
    return (variance * JOURS_PAR_AN) ** 0.5 * 100


def prevoir_risque(rendements):
    return annualiser((rendements**2).ewm(alpha=1 - MEMOIRE, adjust=False).mean())


def prevoir_moyenne(rendements):
    return annualiser((rendements**2).expanding(JOURS_PAR_AN).mean())


def mesurer_risque_reel(rendements):
    return annualiser((rendements**2).rolling(HORIZON).mean().shift(-HORIZON))


def mesurer_erreur(prevision, reel):
    return (prevision - reel).abs().mean()


def comparer(cours):
    rendements = cours["Close"].pct_change().dropna()
    reel = mesurer_risque_reel(rendements)[DEBUT:FIN].iloc[::HORIZON].dropna()

    modele = mesurer_erreur(prevoir_risque(rendements)[reel.index], reel)
    moyenne = mesurer_erreur(prevoir_moyenne(rendements)[reel.index], reel)

    return {
        "Mesures": len(reel),
        "Erreur du modèle": modele,
        "Erreur de la moyenne": moyenne,
        "Amélioration (%)": (1 - modele / moyenne) * 100,
    }


def main():
    resultat = comparer(obtenir_cours(REFERENCE, PERIODE))
    for nom, valeur in resultat.items():
        print(f"{nom} : {valeur:.1f}")

    verdict = "RETENU" if resultat["Amélioration (%)"] >= SEUIL else "ÉCARTÉ"
    print(f"Verdict : {verdict}")


if __name__ == "__main__":
    main()