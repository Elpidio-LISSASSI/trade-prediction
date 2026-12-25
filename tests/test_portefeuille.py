import pytest

from trade_prediction.portefeuille import calculer_couts


def test_aucun_cout_si_rien_ne_change():
    assert calculer_couts(["A", "B"], ["B", "A"], frais=1) == 0


def test_seule_la_part_changee_coute():
    assert calculer_couts(["A", "B"], ["A", "C"], frais=1) == pytest.approx(0.01)