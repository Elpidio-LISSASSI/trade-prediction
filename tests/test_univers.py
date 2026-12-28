import pandas as pd

from trade_prediction.univers import lister_membres, suivre_renommages


def test_on_prend_la_liste_connue_a_la_date_demandee():
    historique = pd.DataFrame(
        {"date": ["2017-06-01", "2018-06-01"], "tickers": ["FB,GE", "FB"]}
    )

    assert lister_membres(historique, "2017-12-29") == ["FB", "GE"]


def test_on_suit_une_entreprise_qui_change_de_symbole():
    changements = pd.DataFrame(
        {
            "date": ["2022-06-09", "2022-06-09"],
            "action": ["add", "remove"],
            "ticker": ["META", "FB"],
            "reason": ["rename", "rename"],
            "related": ["FB", "META"],
        }
    )

    assert suivre_renommages(["FB", "GE"], changements, "2017-12-29") == ["META", "GE"]