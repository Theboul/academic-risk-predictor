import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure

def render_academic_data_view():
    render_page_header(
        titulo="Análisis Exploratorio - Datos Académicos 2017",
        subtitulo="Visualizaciones descriptivas de las variables de rendimiento de los registros estudiante-materia y su relación con el riesgo académico.",
        icon_class="bi-bar-chart-fill"
    )
    
    # Advertencia sobre nota_final = 0 con HTML premium
    st.markdown(r"""
    <div style='background-color: #FFF9E6; border-radius: 8px; padding: 18px; border-left: 5px solid #FFC107; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #856404; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
            <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
            <span>Advertencia sobre Nota Final igual a 0</span>
        </div>
        <p style='margin: 0; font-size: 13.5px; color: #664d03; line-height: 1.5;'>
            Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. 
            Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-activity" style="color: #3b82f6;"></i>
        <span>Comportamiento General del Rendimiento</span>
    </h3>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        render_figure("distribucion_notas.png", "Distribución general de la calificación final (registros estudiante-materia).")
    with col2:
        render_figure("cantidad_riesgo.png", "Conteo absoluto y porcentual de registros estudiante-materia en condición de riesgo (Nota < 51).")
        
    st.divider()
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-bookmarks-fill" style="color: #3b82f6;"></i>
        <span>Rendimiento y Riesgo por Factores Curriculares</span>
    </h3>
    """, unsafe_allow_html=True)
    col3, col4 = st.columns(2)
    with col3:
        render_figure("riesgo_por_nivel.png", "Porcentaje de registros estudiante-materia en riesgo según el semestre/nivel de la materia.")
    with col4:
        render_figure("riesgo_por_carrera.png", "Porcentaje de registros estudiante-materia en riesgo clasificado por carrera del alumno.")
        
    st.divider()
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-exclamation-octagon-fill" style="color: #3b82f6;"></i>
        <span>Incidencia de Repetición y Materias Complejas</span>
    </h3>
    """, unsafe_allow_html=True)
    col5, col6 = st.columns(2)
    with col5:
        render_figure("riesgo_por_repite.png", "Tasa de reprobación en registros estudiante-materia de primera cursada vs repitentes.")
    with col6:
        render_figure("top10_materias_riesgo.png", "Las 10 materias con mayor porcentaje de riesgo académico, considerando únicamente materias con al menos 30 registros.")
        
    st.divider()
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-person-badge-fill" style="color: #3b82f6;"></i>
        <span>Relación de Promedios Históricos (PPA / PPAC)</span>
    </h3>
    """, unsafe_allow_html=True)
    col7, col8 = st.columns(2)
    with col7:
        render_figure("ppa_vs_riesgo.png", "Distribución del Promedio Ponderado Acumulado (PPA) según riesgo.")
    with col8:
        render_figure("ppac_vs_riesgo.png", "Distribución de notas de avance académico (PPAC) según riesgo.")
