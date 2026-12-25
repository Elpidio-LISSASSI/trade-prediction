import pandas as pd
import pytest

from trade_prediction.backtest import simuler_strategie
from trade_prediction.strategie import calculer_positions


def test_la_position_arrive_le_lendemain_du_signal():
    cours = pd.DataFrame({"Close": [10, 10, 10, 50, 50]})

    positions = calculer_positions(cours, duree=3)

    assert positions.tolist() == [False, False, False, False, True]


def test_les_frais_sont_retires_a_chaque_ordre():
    cours = pd.DataFrame({"Close": [100, 100, 100]})
    positions = pd.Series([False, True, True])

    valeur = simuler_strategie(cours, positions, frais=1)

    assert valeur["Close"].iloc[-1] == pytest.approx(99)