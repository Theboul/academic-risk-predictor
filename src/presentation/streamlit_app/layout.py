import streamlit as st
from src.presentation.streamlit_app.components.sidebar import render_sidebar
from src.presentation.streamlit_app.router import route_page

def render_layout():
    """
    Configura y renderiza el layout principal de la aplicación Streamlit.
    """
    # Aplicar estilos CSS personalizados comunes y cargar Bootstrap Icons
    st.markdown(r"""
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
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
        /* Sidebar navigation list styling and icons */
        div[data-testid="stRadio"] label p,
        div[data-testid="stRadio"] label span {
            font-size: 14px;
            font-weight: 500;
            color: #334155;
        }
        /* Icon injections for each page */
        div[data-testid="stRadio"] label:nth-of-type(1) p::before,
        div[data-testid="stRadio"] label:nth-of-type(1) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F424"; /* house-fill */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(2) p::before,
        div[data-testid="stRadio"] label:nth-of-type(2) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F17A"; /* bar-chart-fill */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(3) p::before,
        div[data-testid="stRadio"] label:nth-of-type(3) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F6B1"; /* robot */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(4) p::before,
        div[data-testid="stRadio"] label:nth-of-type(4) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F3E2"; /* gear-fill */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(5) p::before,
        div[data-testid="stRadio"] label:nth-of-type(5) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F3F2"; /* graph-up */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(6) p::before,
        div[data-testid="stRadio"] label:nth-of-type(6) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F2D6"; /* cpu */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(7) p::before,
        div[data-testid="stRadio"] label:nth-of-type(7) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F38B"; /* file-earmark-text */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
        div[data-testid="stRadio"] label:nth-of-type(8) p::before,
        div[data-testid="stRadio"] label:nth-of-type(8) span::before {
            font-family: "bootstrap-icons" !important;
            content: "\F192"; /* book-fill */
            margin-right: 8px;
            color: #3b82f6;
            font-weight: bold;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Renderizar barra lateral y obtener la página activa
    pagina_activa = render_sidebar()
    
    # Rutear la vista seleccionada
    route_page(pagina_activa)
