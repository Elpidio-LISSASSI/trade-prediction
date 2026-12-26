from datetime import datetime
from zoneinfo import ZoneInfo

FUSEAU = ZoneInfo("Europe/Paris")
HEURE_BILAN = 8


def lire_heure():
    return datetime.now(FUSEAU)


def bilan_a_envoyer(memoire, maintenant):
    deja_envoye = memoire.get("bilan") == str(maintenant.date())
    return maintenant.hour >= HEURE_BILAN and not deja_envoye


def noter_bilan(memoire, maintenant):
    memoire["bilan"] = str(maintenant.date())