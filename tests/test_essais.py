import pytest

from trade_prediction.essais import reessayer


def test_on_reussit_au_troisieme_essai():
    reponses = iter([ValueError("panne"), ValueError("panne"), "cours"])

    def action():
        reponse = next(reponses)
        if isinstance(reponse, ValueError):
            raise reponse
        return reponse

    assert reessayer(action, pause=0) == "cours"


def test_une_panne_durable_reste_visible():
    def action():
        raise ValueError("panne")

    with pytest.raises(ValueError, match="panne"):
        reessayer(action, pause=0)