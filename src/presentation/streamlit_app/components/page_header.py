import streamlit as st

def render_page_header(titulo: str, subtitulo: str = None):
    st.title(titulo)
    if subtitulo:
        st.markdown(subtitulo)
    st.write("")
