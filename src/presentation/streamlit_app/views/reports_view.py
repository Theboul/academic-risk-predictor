import streamlit as st
from pathlib import Path
from src.infrastructure.config import settings
from src.presentation.streamlit_app.components.page_header import render_page_header

def render_reports_view():
    render_page_header(
        titulo="Informes y Descargas",
        subtitulo="Visualice y descargue los reportes técnicos y de negocio generados por el sistema.",
        icon_class="bi-file-earmark-text-fill"
    )
    
    informe_path = settings.INFORME_EVALUACION_PATH
    resumen_path = settings.RESUMEN_EJECUTIVO_PATH
    reglas_path = settings.REGLAS_DT_PATH
    
    tab_resumen, tab_informe, tab_reglas = st.tabs([
        "Resumen Ejecutivo",
        "Informe Técnico de Evaluación",
        "Reglas del Árbol de Decisión"
    ])
    
    with tab_resumen:
        if resumen_path.exists():
            with open(resumen_path, "r", encoding="utf-8") as f:
                content = f.read()
            st.markdown(content)
            st.download_button(
                label="Descargar Resumen Ejecutivo (.md)",
                data=content,
                file_name="resumen_ejecutivo.md",
                mime="text/markdown",
                width="stretch"
            )
        else:
            st.markdown(r"""
            <div style='background-color: #FFF9E6; border-radius: 8px; padding: 15px; border-left: 5px solid #FFC107; color: #856404; display: flex; align-items: center; gap: 8px; margin-bottom: 15px;'>
                <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
                <span>El resumen ejecutivo no ha sido generado aún. Inicie el pipeline de entrenamiento para crearlo.</span>
            </div>
            """, unsafe_allow_html=True)
            
    with tab_informe:
        if informe_path.exists():
            with open(informe_path, "r", encoding="utf-8") as f:
                content = f.read()
            st.markdown(content)
            st.download_button(
                label="Descargar Informe Técnico (.md)",
                data=content,
                file_name="informe_evaluacion_modelos.md",
                mime="text/markdown",
                width="stretch"
            )
        else:
            st.markdown(r"""
            <div style='background-color: #FFF9E6; border-radius: 8px; padding: 15px; border-left: 5px solid #FFC107; color: #856404; display: flex; align-items: center; gap: 8px; margin-bottom: 15px;'>
                <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
                <span>El informe de evaluación no ha sido generado aún. Inicie el pipeline de entrenamiento para crearlo.</span>
            </div>
            """, unsafe_allow_html=True)
            
    with tab_reglas:
        if reglas_path.exists():
            with open(reglas_path, "r", encoding="utf-8") as f:
                content = f.read()
            st.text_area("Reglas de clasificación deducidas por el árbol explicativo:", content, height=450)
            st.download_button(
                label="Descargar Reglas (.txt)",
                data=content,
                file_name="reglas_decision_tree.txt",
                mime="text/plain",
                width="stretch"
            )
        else:
            st.markdown(r"""
            <div style='background-color: #FFF9E6; border-radius: 8px; padding: 15px; border-left: 5px solid #FFC107; color: #856404; display: flex; align-items: center; gap: 8px; margin-bottom: 15px;'>
                <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
                <span>Las reglas del árbol no han sido generadas aún. Inicie el pipeline de entrenamiento para crearlas.</span>
            </div>
            """, unsafe_allow_html=True)
