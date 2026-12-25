# Affichage des résultats
def afficher_entete(periode):
    print(f"Période : {periode}")
    print(f"{'Nom':<10} {'Var. %':>9} {'Écart':>9} {'Perte max':>10}")


def afficher_ligne(nom, variation, ecart, perte):
    print(f"{nom:<10} {variation:>+9.2f} {ecart:>+9.2f} {perte:>10.2f}")
