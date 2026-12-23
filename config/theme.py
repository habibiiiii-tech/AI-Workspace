"""Gemeinsame Farbtokens und responsive Darstellung."""

from urllib.parse import quote

import streamlit as st

PALETTES = {
    "Hell": "#F7F7F5 #FFFFFF #F0F0EE #202124 #646970 #E2E3E5 #A95120 #18734A #B53636",
    "Dunkel": "#131416 #1B1D20 #17191C #E8E9EB #A1A6AE #303338 #D98B50 #49B882 #E16B6B",
}
TOKENS = "bg surface nav ink muted line accent gain loss"

CSS = """
.stApp [data-testid=stText],.stApp [data-testid=stText] * {color:var(--ink)!important;font-family:system-ui,sans-serif}
[role=option], [role=option] * {color:var(--ink)!important}
[role=option]:is(:hover,[aria-selected=true],[data-focused]) {box-shadow:inset 3px 0 var(--accent);background:var(--nav)!important}
.stApp [data-testid=stSidebar] [role=radiogroup][aria-orientation=vertical] {width:min(199px,calc(85vw - 53px))!important;max-width:none!important}
.demo-note {color:var(--muted);font-size:.875rem;line-height:1.5}
.stApp [role=radiogroup] label > div > div:first-child {display:none!important}
.stApp [role=radiogroup][aria-orientation=vertical] label {margin:0!important}
.stApp, body {
 font-family:system-ui,sans-serif; font-variant-numeric:tabular-nums;
 color:var(--ink); background:var(--bg);
}
.stApp .block-container {padding:2.6rem clamp(1rem,2.4vw,2.5rem) 1.5rem;max-width:none}
.stApp h1 {font-size:clamp(1.625rem,2vw,1.875rem);font-weight:650;letter-spacing:-.03em;padding:0}
.stApp h2,.stApp h3 {font-size:1.125rem;font-weight:600}
.stApp :is(h1,h2,h3,label,p,button) {color:var(--ink);font-family:inherit}
.stApp [data-testid="stSidebar"] {background:var(--nav);border-right:1px solid var(--line);min-width:0}
.stApp [data-testid=stSidebarContent] {padding-inline:16px!important}
.stApp [data-testid=stSidebarCollapseButton] {visibility:visible!important;opacity:1!important}
.stApp [data-testid=stSidebarCollapseButton] * {color:var(--ink)!important;opacity:1!important}
.stApp [data-testid=stSidebar] [data-testid=stRadio] {width:100%}
.brand {font-size:1rem;font-weight:670;letter-spacing:-.04em;margin-bottom:4px; color:var(--ink)}
.stApp [role=radiogroup] {gap:3px}
.stApp [role=radiogroup] label {margin:0;padding:7px 12px;border-radius:4px;cursor:pointer}

.stApp [role=radiogroup] label p {font-size:.875rem;font-weight:500;line-height:24px}
.stApp [role=radiogroup] label:hover {background:var(--line)}
.stApp [role=radiogroup] label:has(input:checked) {background:var(--surface)}
.stApp [role=radiogroup] label:has(input:checked) p {color:var(--accent);font-weight:650}
.stApp [data-testid="stSidebar"] [role=radiogroup] label {width:100%;border-left:3px solid transparent}
.stApp [data-testid="stSidebar"] label:has(input:checked) {border-left-color:var(--accent)}
.st-key-market_filters [role=radiogroup] {background:var(--nav);border:1px solid var(--line);padding:3px;border-radius:6px}
.st-key-market_filters [role=radiogroup] label {padding:3px 12px}
.stApp :is(button,input):focus-visible,.stApp label:has(input:focus-visible) {outline:2px solid var(--accent);outline-offset:2px}
.market {container-type:inline-size}
.rankings {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
@container (max-width:860px){.rankings{grid-template-columns:1fr}}
.market table.quotes {width:100%;border-collapse:collapse;font-size:.875rem;color:var(--ink);background:var(--surface);font-variant-numeric:tabular-nums}
.quotes caption,.news h2 {text-align:left;background:var(--bg);color:var(--ink);font-size:1.0625rem;font-weight:620;padding:6px 0 12px}
.market .quotes :is(th,td) {border:none;border-bottom:1px solid var(--line);padding:8px 12px;text-align:left;font-weight:400;line-height:1.45}
.market .quotes thead th,.quotes td:nth-child(2) {color:var(--muted);font-size:.8125rem}
.market .quotes :is(th,td):nth-child(n+3) {text-align:right;white-space:nowrap}
.market .quotes td.gain {color:var(--gain);font-weight:600}
.market .quotes td.loss {color:var(--loss);font-weight:600}
.quotes tbody tr:hover {background:var(--nav)}
.news {color:var(--ink);margin-top:10px}
.news small {color:var(--muted);font-size:.8125rem;font-weight:400;margin-left:10px}
.news ul {list-style:none;padding:0;margin:0}
.news li {display:flex;gap:20px;border-top:1px solid var(--line);padding:9px 0;font-size:.875rem;line-height:1.5}
.news time {color:var(--muted);font-variant-numeric:tabular-nums}
@container (max-width:450px){
.market table.quotes,.market .quotes thead th,.quotes td:nth-child(2){font-size:.8125rem}
.market .quotes :is(th,td){padding:9px 4px}
}
.stApp [role=tab][aria-selected=true] p,.stApp button:hover p {color:var(--accent)}
.stApp :is(.stButton,.stDownloadButton) button {background:var(--surface);border:1px solid var(--line);border-radius:5px}
.stApp :is(.stButton,.stDownloadButton) button:hover {border-color:var(--accent)}
.stApp table:not(.quotes) {color:var(--ink);background:var(--surface);font-size:.875rem}
[role=listbox] [role=option]:is(:hover,[aria-selected=true],[data-focused]) {background:var(--nav)!important;color:var(--ink)!important}
.stApp [data-testid=stFileUploaderDropzone] button {background:var(--nav);color:var(--ink)}
.market .quotes tbody th {font-weight:550;overflow-wrap:anywhere}
.stApp :is(h1,h2,h3,p,label,input,textarea,button,table,small),[role=option] {font-family:system-ui,sans-serif}
.stApp header {height:2rem!important;min-height:0!important;background:var(--bg)}
.stApp [data-testid=stCaptionContainer],.stApp [data-testid=stCaptionContainer] * {
 opacity:1!important;color:var(--muted)!important;font-size:.875rem
}

/* Navigation: native Tastaturbedienung und Einklappfunktion erhalten. */
.stApp [data-testid=stSidebar] {width:252px!important;max-width:85vw}
.stApp [data-testid=stSidebarHeader] {padding:8px 16px;min-height:36px;height:auto}
.stApp [data-testid=stSidebarUserContent] {padding:0 0 16px}
.stApp [data-testid=stSidebar] :is([role=radiogroup],[role=radiogroup]>div,[role=radiogroup] label) {
 display:flex;width:100%!important;max-width:none;align-self:stretch
}
.stApp [data-testid=stSidebar] [role=radiogroup]>div:last-child {margin-top:12px;border-top:1px solid var(--line);padding-top:12px}
.stApp [data-testid=stSidebar] [role=radiogroup] label {align-items:center;gap:10px}
.stApp [data-testid=stSidebar] [role=radiogroup] label::before {
 content:"";width:16px;height:16px;flex:none;background:var(--muted);mask:var(--icon) center/contain no-repeat
}
.stApp [data-testid=stSidebar] label:has(input:checked)::before {background:var(--accent)}
.stApp :is([data-testid=stSidebarCollapseButton],[data-testid=stExpandSidebarButton],header button),
.stApp :is([data-testid=stSidebarCollapseButton],header button) * {color:var(--ink)!important;opacity:1!important}
.stApp :is(header,[data-testid=stSidebarHeader]) button:hover {background:var(--line)}

/* Einstellungen, Statusmeldungen und außerhalb der App gerenderte Menüs. */
.stApp [data-testid=stTabs] {max-width:720px}
.stApp :is([data-testid=stAlertContainer],[role=alert],[role=dialog]),[role=dialog] {
 color:var(--ink)!important;background:var(--surface)!important;border-left:3px solid var(--accent)
}
.stApp [data-testid=stAlertContainer] * {color:var(--ink)!important}
.stApp :is(input,textarea,[role=combobox],[data-testid=stFileUploaderDropzone]),[role=listbox],[role=option] {
 background:var(--surface);color:var(--ink);border-color:var(--line)
}
.stApp [data-testid=stFileUploaderDropzoneInstructions],.stApp [data-testid=stFileUploaderDropzoneInstructions] * {
 color:var(--muted)!important;opacity:1!important;font-size:.875rem
}
.stApp [data-testid=stFileUploaderDropzone] button {background:var(--nav);color:var(--ink)}
.stApp [data-testid=stFileUploaderDropzone] button * {color:var(--ink)!important}
[data-testid=stSelectbox] button,[data-testid=stSelectbox] [role=group], [data-testid=stTextInput] div:has(>input), [role=listbox] [role=option] {background-color:var(--surface)!important;color:var(--ink)!important}
[role=listbox] [role=option]:is(:hover,[aria-selected=true],[data-focused]) {background:var(--nav)!important;color:var(--ink)!important}
.stApp :is(input,textarea)::placeholder {color:var(--muted);opacity:1}
.stApp [role=tab][aria-selected=true] p,.stApp button:hover p {color:var(--accent)}
.stApp [role=tab]:focus-visible {outline:2px solid var(--accent);outline-offset:-2px}
@media(max-width:600px){
.stApp .block-container{padding:3.8rem 12px 1rem}
.stApp [role=radiogroup] label{min-height:40px}
.stApp [role=tablist] {flex-wrap:wrap;height:auto;gap:8px}
.stApp table:not(.quotes){font-size:.8125rem;overflow-wrap:anywhere}
.stApp table:not(.quotes) :is(td,th){padding:5px}
}
"""


def _icons():
    # Lokale SVG-Pfade in der Reihenfolge der sechs Menüpunkte.
    paths = (
        "M3 19V5M3 19H21M6 14L11 9L15 12L21 5",
        "M3 5H21M3 12H21M3 19H21M8 3V7M16 10V14M10 17V21",
        "M3 7H21V20H3ZM8 7V4H16V7M3 12H21M12 12V14",
        "M6 3H18V21L12 16L6 21Z",
        "M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10M15 15L21 21",
        "M12 3V5M12 19V21M3 12H5M19 12H21M6 6L7 7M17 17L18 18M6 18L7 17M17 7L18 6M19 12A7 7 0 1 1 5 12A7 7 0 1 1 19 12M15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12",
    )
    rules = []
    for i, path in enumerate(paths, 1):
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="1.8" stroke-linejoin="round"><path d="{path}"/></svg>"""
        rules.append(
            f'[data-testid=stSidebar] [role=radiogroup]>div:nth-child({i}){{--icon:url("data:image/svg+xml,{quote(svg)}")}}'
        )
    return "".join(rules)


def apply_design():
    theme = st.session_state.theme
    values = zip(TOKENS.split(), PALETTES[theme].split(), strict=True)
    tokens = "".join(f"--{key}:{value};" for key, value in values)
    scheme = "dark" if theme == "Dunkel" else "light"
    st.html(f"<style>:root{{{tokens}color-scheme:{scheme}}}{CSS}{_icons()}</style>")
