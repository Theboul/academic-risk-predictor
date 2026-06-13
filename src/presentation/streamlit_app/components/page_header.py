import streamlit as st

def render_page_header(titulo: str, subtitulo: str = None, icon_class: str = None):
    if icon_class:
        st.markdown(f"""
        <h1 style='display: flex; align-items: center; gap: 12px; color: #1e3a8a; font-size: 2.25rem; font-weight: 700; margin-bottom: 8px; padding-top: 0px;'>
            <i class="bi {icon_class}" style="color: #3b82f6; font-size: 2.25rem; display: inline-flex; align-items: center;"></i>
            <span>{titulo}</span>
        </h1>
        """, unsafe_allow_html=True)
    else:
        st.title(titulo)
    if subtitulo:
        st.markdown(subtitulo)
    st.write("")
