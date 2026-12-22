import streamlit as st

from components.common import section_title


def render(workspace):
    section_title(
        "Gespeicherte Inhalte",
        "Deine Favoriten und wichtigen Informationen an einem Ort.",
    )

    st.subheader("Favorisierte Projekte")

    favorites = [p for p in workspace.projects if p["favorite"]]

    if favorites:
        for project in favorites:
            st.write("★ " + project["name"])

    else:
        st.caption("Noch keine favorisierten Projekte.")

    st.divider()

    st.subheader("Gespeichertes Wissen")

    for item in workspace.knowledge:
        with st.expander(item["title"]):
            st.write(item["content"])
