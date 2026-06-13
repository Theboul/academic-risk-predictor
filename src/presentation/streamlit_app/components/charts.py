import streamlit as st
from pathlib import Path
from src.infrastructure.config import settings

def render_figure(filename: str, caption: str):
    fig_path = settings.FIGURES_DIR / filename
    if fig_path.exists():
        st.image(str(fig_path), width="stretch", caption=caption)
    else:
        st.warning(f"El gráfico '{filename}' no está disponible. Asegúrese de ejecutar el pipeline o el entrenamiento primero.")
