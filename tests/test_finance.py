from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from services.backup import export_backup, read_backup
from tests.test_backup import full
from views.finance import PAGES


def start():
    return AppTest.from_file(
        str(Path(__file__).parents[1] / "app.py"), default_timeout=15
    ).run()


def test_navigation():
    a = start()
    assert a.title[0].value == "Marktübersicht"
    assert a.sidebar.radio[0].options == list(PAGES)
    for name in PAGES:
        a.sidebar.radio[0].set_value(name).run()
        assert a.title[0].value == name and not a.error and not a.exception


@pytest.mark.parametrize(
    "asset,prefix", [("Aktien", "XA"), ("ETFs", "XE"), ("Krypto", "XK")]
)
def test_market_filters(asset, prefix):
    a = start()
    a.radio[0].set_value(asset).run()
    for label, n in [("Top 10", 10), ("Top 5", 5)]:
        a.radio[1].set_value(label).run()
        html = "".join(node.proto.body for node in a.get("html"))
        assert html.count('scope="row"') == 2 * n and prefix + "01" in html
        assert html.count('class="gain"') == html.count('class="loss"') == n
        assert "Beispielnachrichten" in html


def test_old_session_and_restore():
    a = start()
    old = full()
    old["next_page"] = "Meine Projekte"
    for key, value in old.items():
        a.session_state[key] = value
    a.run()
    assert (
        a.title[0].value == "Marktübersicht"
        and a.session_state.projects == old["projects"]
    )
    a.sidebar.radio[0].set_value("Einstellungen").run()
    a.selectbox[0].set_value("Hell").run()
    assert a.session_state.theme == "Hell"
    raw = export_backup(old)[1]
    a.file_uploader[0].set_value(("test.json", raw, "application/json")).run()
    a.text_input[-1].input("WIEDERHERSTELLEN")
    next(
        b for b in a.button if b.label == "Alle Daten und Einstellungen ersetzen"
    ).click().run()
    assert a.session_state.theme == "Dunkel"
    assert (
        read_backup(export_backup(a.session_state)[1])["data"]
        == read_backup(raw)["data"]
    )


def test_protected_reset_on_finance_page():
    a = start()
    a.session_state.projects = full()["projects"]
    a.sidebar.radio[0].set_value("Einstellungen").run()

    def click(label):
        next(b for b in a.button if b.label == label).click().run()
        assert not a.exception

    click("Arbeitsdaten löschen")
    click("Endgültig löschen")
    assert a.error and a.session_state.projects
    click("Abbrechen")
    assert a.session_state.projects
    click("Arbeitsdaten löschen")
    a.text_input[-1].input("LÖSCHEN")
    click("Endgültig löschen")
    assert a.success and not a.session_state.projects


def test_order_and_unique_symbols():
    from services.demo_market import ASSETS, rankings

    for asset in ASSETS:
        winners, losers = rankings(asset, 10)
        assert len({r[1] for r in winners + losers}) == 20
        assert winners == sorted(winners, key=lambda r: -r[3])
        assert losers == sorted(losers, key=lambda r: r[3])
        assert rankings(asset, 5) == (winners[:5], losers[:5])
