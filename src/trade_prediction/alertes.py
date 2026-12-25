import pandas as pd


def mesurer_mouvement(cours, duree=60):
    rendements = cours["Close"].pct_change() * 100
    habituel = rendements.abs().rolling(duree).median().shift(1)

    return {
        "Date": cours.index[-1].date(),
        "Variation (%)": rendements.iloc[-1],
        "Habituel (%)": habituel.iloc[-1],
        "Ampleur": rendements.iloc[-1] / habituel.iloc[-1],
    }


def mesurer_mouvements(cours_par_symbole):
    lignes = {
        symbole: mesurer_mouvement(cours)
        for symbole, cours in cours_par_symbole.items()
    }
    mouvements = pd.DataFrame.from_dict(lignes, orient="index")
    return mouvements.sort_values("Ampleur", key=abs, ascending=False).round(2)


def trouver_alertes(mouvements, seuil=3):
    return mouvements[mouvements["Ampleur"].abs() >= seuil]