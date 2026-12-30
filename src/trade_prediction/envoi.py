import os

import requests


def appeler_telegram(action, contenu, fichiers=None):
    jeton = os.environ["TELEGRAM_JETON"]
    destinataire = os.environ["TELEGRAM_DESTINATAIRE"]

    try:
        reponse = requests.post(
            f"https://api.telegram.org/bot{jeton}/{action}",
            data={"chat_id": destinataire, **contenu},
            files=fichiers,
            timeout=10,
        )
    except requests.RequestException:
        raise RuntimeError("Telegram est injoignable") from None

    if not reponse.ok:
        raise RuntimeError(f"Telegram a refusé l'envoi (code {reponse.status_code})")


def envoyer_message(texte):
    appeler_telegram("sendMessage", {"text": texte})


def envoyer_fichier(chemin, legende):
    with chemin.open("rb") as fichier:
        appeler_telegram(
            "sendDocument", {"caption": legende}, {"document": (chemin.name, fichier)}
        )