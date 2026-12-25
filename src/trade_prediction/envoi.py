import os

import requests


def envoyer_message(texte):
    jeton = os.environ["TELEGRAM_JETON"]
    destinataire = os.environ["TELEGRAM_DESTINATAIRE"]

    try:
        reponse = requests.post(
            f"https://api.telegram.org/bot{jeton}/sendMessage",
            json={"chat_id": destinataire, "text": texte},
            timeout=10,
        )
    except requests.RequestException:
        raise RuntimeError("Telegram est injoignable") from None

    if not reponse.ok:
        raison = reponse.json()["description"]
        raise RuntimeError(f"Telegram a refusé l'envoi : {raison}")