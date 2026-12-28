import time


def reessayer(action, essais=3, pause=5):
    for numero in range(1, essais):
        try:
            return action()
        except Exception as erreur:  # noqa: BLE001
            print(f"Essai {numero} raté : {erreur}")
            time.sleep(pause * numero)

    return action()
