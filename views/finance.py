from html import escape

import streamlit as st

from services.demo_market import ASSETS, NEWS, rankings

EMPTY = {
    "Screener": "Die Suche nach Wertpapieren mit eigenen Filterkriterien ist noch nicht verfügbar.",
    "Depot": "Das Erfassen von Positionen und die Auswertung der Depotentwicklung sind noch nicht verfügbar.",
    "Watchlist": "Das Speichern und Beobachten einzelner Werte ist noch nicht verfügbar.",
    "Research": "Unternehmensanalysen und Marktberichte sind in dieser Vorschau noch nicht verfügbar.",
}
PAGES = ("Marktübersicht", *EMPTY, "Einstellungen")


def table(title, rows):
    body = ""
    for name, symbol, cents, change in rows:
        price = f"{cents / 100:.2f}".replace(".", ",")
        percent = f"{change / 100:+.2f}".replace(".", ",").replace("-", "−")
        color = "gain" if change > 0 else "loss"
        body += f'<tr><th scope="row">{escape(name)}</th><td>{escape(symbol)}</td><td>{price} €</td><td class="{color}">{percent} %</td></tr>'
    return f"""<table class="quotes"><caption>{title}</caption>
    <thead><tr><th>Name</th><th>Symbol</th><th>Kurs</th><th>Änderung</th></tr></thead>
    <tbody>{body}</tbody></table>"""


def render(selected):
    st.title(selected)
    if selected in EMPTY:
        st.divider()
        st.caption(EMPTY[selected])
        return
    st.html(
        '<div class="demo-note">Demodaten · Alle Werte, Kurse und Nachrichten sind frei erfunden.</div>'
    )
    with st.container(
        horizontal=True, horizontal_alignment="distribute", key="market_filters"
    ):
        asset = st.radio(
            "Anlageklasse",
            list(ASSETS),
            horizontal=True,
            label_visibility="collapsed",
            width="content",
        )
        limit = st.radio(
            "Rangliste",
            ["Top 5", "Top 10"],
            horizontal=True,
            label_visibility="collapsed",
            width="content",
        )
    winners, losers = rankings(asset, 5 if limit == "Top 5" else 10)
    st.html(
        '<div class="market"><div class="rankings">'
        + table("Tagesgewinner", winners)
        + table("Tagesverlierer", losers)
        + "</div></div>"
    )
    news = "".join(
        f"<li><time>{stamp}</time><span>{escape(headline)}</span></li>"
        for stamp, headline in zip(
            ("14:35", "12:10", "09:20"), NEWS[asset], strict=True
        )
    )
    st.html(
        f'<section class="news"><h2>Nachrichten <small>Beispielnachrichten</small></h2><ul>{news}</ul></section>'
    )
