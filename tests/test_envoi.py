from types import SimpleNamespace

from trade_prediction import envoi


def test_envoyer_fichier_joint_le_bon_document(tmp_path, monkeypatch):
    recu = {}

    def faux_post(adresse, data, files, timeout):
        recu.update(adresse=adresse, data=data, nom=files["document"][0])
        recu["contenu"] = files["document"][1].read()
        return SimpleNamespace(ok=True)

    monkeypatch.setenv("TELEGRAM_JETON", "faux")
    monkeypatch.setenv("TELEGRAM_DESTINATAIRE", "1")
    monkeypatch.setattr(envoi.requests, "post", faux_post)

    fichier = tmp_path / "compte.json"
    fichier.write_text("{}")
    envoi.envoyer_fichier(fichier, "Sauvegarde")

    assert recu["adresse"].endswith("/sendDocument")
    assert recu["data"] == {"chat_id": "1", "caption": "Sauvegarde"}
    assert recu["nom"] == "compte.json"
    assert recu["contenu"] == b"{}"