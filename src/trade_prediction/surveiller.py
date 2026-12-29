from trade_prediction.alertes import mesurer_mouvements, trouver_alertes
from trade_prediction.donnees import charger_cours_en_euros
from trade_prediction.envoi import envoyer_message
from trade_prediction.messages import rediger_message


def main():
    cours = charger_cours_en_euros()
    alertes = trouver_alertes(mesurer_mouvements(cours))
    envoyer_message(rediger_message(alertes))


if __name__ == "__main__":
    main()