import streamlit as st
from src.presentation.streamlit_app.layout import render_layout

# Configuración inicial de la página (Debe ser la primera llamada de Streamlit)
st.set_page_config(
    page_title="Riesgo Académico - Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Renderizar el layout principal de la aplicación
if __name__ == "__main__":
    render_layout()
