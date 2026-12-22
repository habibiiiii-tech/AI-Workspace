
import streamlit as st

# Seiteneinstellungen
st.set_page_config(
    page_title="AI Workspace",
    page_icon="🧠",
    layout="wide"
)

# Titel und Beschreibung
st.title("🧠 AI Workspace")
st.caption("Deine persönliche Plattform für intelligente KI-Anwendungen")

st.divider()

# Navigation
st.sidebar.title("Navigation")

bereich = st.sidebar.radio(
    "Wähle deinen Bereich:",
    [
        "Dashboard",
        "Investment & Finanzen",
        "Lernen & Wissen",
        "Beruf & Business",
        "Sport & Ernährung"
    ]
)

# Hauptbereich
if bereich == "Dashboard":

    st.header("Willkommen in deinem AI Workspace")

    st.write(
        "Hier entsteht deine persönliche Plattform "
        "für Recherche, Analyse und intelligente Anwendungen."
    )

    st.subheader("Was möchtest du heute untersuchen?")

    thema = st.text_area(
        "Deine Fragestellung",
        placeholder="Beschreibe hier dein Thema oder deine Idee..."
    )

    if st.button("Recherche vorbereiten"):
        if thema.strip():
            st.success("Deine Anfrage wurde aufgenommen.")
            st.info(
                "Die Verbindung zu einem KI-Modell "
                "richten wir im nächsten Entwicklungsschritt ein."
            )
            st.write("Deine Anfrage:", thema)
        else:
            st.warning("Bitte gib zuerst eine Fragestellung ein.")

else:
    st.header(bereich)
    st.info("Dieser Bereich wird später mit eigenen KI-Funktionen ausgestattet.")
