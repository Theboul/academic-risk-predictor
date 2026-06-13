import streamlit as st
from src.presentation.streamlit_app.components.sidebar import render_sidebar
from src.presentation.streamlit_app.router import route_page

def render_layout():
    """
    Configura y renderiza el layout principal de la aplicación Streamlit.
    """
    # Aplicar estilos CSS personalizados comunes para una estética premium
    st.markdown("""
    <style>
        .main {
            background-color: #FAFAFA;
        }
        .stButton>button {
            border-radius: 6px;
            font-weight: 600;
        }
        /* Custom sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #F8F9FA;
            border-right: 1px solid #E9ECEF;
        }
        /* Alerts styling customization */
        div[data-testid="stAlert"] {
            border-radius: 8px;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Renderizar barra lateral y obtener la página activa
    pagina_activa = render_sidebar()
    
    # Rutear la vista seleccionada
    route_page(pagina_activa)
