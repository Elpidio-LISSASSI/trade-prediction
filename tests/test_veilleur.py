import pandas as pd

from trade_prediction import veilleur


def test_un_tour_surveille_aussi_les_placements(monkeypatch):
    surveilles, messages = [], []

    def mesurer(symboles):
        surveilles.extend(symboles)
        return pd.DataFrame(
            {"Prix": 106.0, "Variation (%)": -1.2, "Ampleur": -4.0, "Age (min)": 5},
            index=["IEGA.AS"],
        )

    monkeypatch.setattr(veilleur, "mesurer_tout", mesurer)
    monkeypatch.setattr(veilleur, "charger_memoire", dict)
    monkeypatch.setattr(veilleur, "garder_nouvelles", lambda alertes, _: alertes)
    monkeypatch.setattr(veilleur, "enregistrer_memoire", lambda _: None)
    monkeypatch.setattr(veilleur, "bilan_a_envoyer", lambda *_: False)
    monkeypatch.setattr(veilleur, "envoyer_message", messages.append)
    monkeypatch.setattr(veilleur, "investir", lambda: None)
    monkeypatch.setattr(veilleur, "publier_tableau", lambda _: None)

    veilleur.faire_un_tour()

    assert {"IWDA.AS", "IEGA.AS", "4GLD.DE"} <= set(surveilles)
    assert "Obligations d'État : baisse de 1,2 %" in messages[0]