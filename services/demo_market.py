"""Erfundene Instrumente und Kurse. Keine Verbindung zu Marktdiensten."""

ASSETS = {
    "Aktien": (
        "A",
        "Velmora Nuvello Corvane Orithex Fennaro Zalvion Lentara Brivelo Tervana Novyra Calvero Elvanta Virello Torvex Solmira Quenvo Pentalis Marvona Brevion Lumetra",
    ),
    "ETFs": (
        "E",
        "Weltkern Nordwert Südpfad Küstenmix Fernblick Waldindex Talwerte Morgenrot Kernmix Landbogen Flusskorb Höhenmix Hafenwert Grünbogen Stadtmix Feldkern Bergkorb Ostpfad Inselwert Seemix",
    ),
    "Krypto": (
        "K",
        "Zyphra Quorix Luvion Orkavo Venyra Nuvex Solvyn Kyvoro Tylora Xeruvo Uvello Ravexa Minyro Voryx Tazaro Pluvio Klyron Fenyxa Wynoro Elqora",
    ),
}
NEWS = {
    "Aktien": (
        "Velmora eröffnet ein neues Entwicklungszentrum",
        "Zalvion stellt seine Pläne für das nächste Geschäftsjahr vor",
        "Nuvello erweitert die Produktion am Standort Nordhafen",
    ),
    "ETFs": (
        "Weltkern nimmt drei neue Branchen in den Index auf",
        "Nordwert senkt die jährliche Verwaltungsgebühr",
        "Küstenmix passt die Gewichtung der Regionen an",
    ),
    "Krypto": (
        "Zyphra erprobt ein neues Abrechnungsverfahren",
        "Quorix veröffentlicht den Zeitplan für das Netzwerkupdate",
        "Luvion erweitert die Testumgebung für Entwickler",
    ),
}


def rankings(asset, limit):
    prefix, names = ASSETS[asset]
    offset = {"A": 0, "E": 1, "K": 2}[prefix]
    rows = []
    for i, name in enumerate(names.split()):
        delta = 963 - i * 43 if i < 10 else -842 + (i - 10) * 38
        price = 1234 + ((i * 7531 + offset * 3127 + 17304) % 42600)
        rows.append(
            (
                name + (" ETF" if prefix == "E" else ""),
                f"X{prefix}{i + 1:02}",
                price,
                delta // (2 if prefix == "E" else 1) + offset * 13,
            )
        )
    return (
        sorted((r for r in rows if r[3] > 0), key=lambda r: -r[3])[:limit],
        sorted((r for r in rows if r[3] < 0), key=lambda r: r[3])[:limit],
    )
