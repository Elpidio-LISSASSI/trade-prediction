# controle.py
def trouver_sauts(cours, seuil=20):
    variations = cours["Close"].pct_change() * 100
    return variations[variations.abs() > seuil]


def mesurer_plus_long_trou(cours):
    ecarts = cours.index.to_series().diff().dt.days
    return int(ecarts.max())
