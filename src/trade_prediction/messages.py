def rediger_ligne(symbole, alerte):
    sens = "monte" if alerte["Variation (%)"] > 0 else "baisse"
    variation = abs(alerte["Variation (%)"])
    ampleur = abs(alerte["Ampleur"])
    return f"{symbole} {sens} de {variation:.1f} % ({ampleur:.0f} fois l'habitude)"


def rediger_message(alertes):
    if alertes.empty:
        return "Aucun mouvement inhabituel."

    lignes = [rediger_ligne(symbole, alerte) for symbole, alerte in alertes.iterrows()]
    return "\n".join(lignes)