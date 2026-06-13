import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure

def render_academic_data_view():
    render_page_header(
        "📊 Análisis Exploratorio - Datos Académicos 2017",
        "Visualizaciones descriptivas de las variables de rendimiento de los registros estudiante-materia y su relación con el riesgo académico."
    )
    
    # Advertencia sobre nota_final = 0
    st.warning(
        "⚠️ **Advertencia sobre Nota Final igual a 0:**\n"
        "Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. "
        "Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa."
    )
    
    st.markdown("### Comportamiento General del Rendimiento")
    col1, col2 = st.columns(2)
    with col1:
        render_figure("distribucion_notas.png", "Distribución general de la calificación final (registros estudiante-materia).")
    with col2:
        render_figure("cantidad_riesgo.png", "Conteo absoluto y porcentual de registros estudiante-materia en condición de riesgo (Nota < 51).")
        
    st.divider()
    st.markdown("### Rendimiento y Riesgo por Factores Curriculares")
    col3, col4 = st.columns(2)
    with col3:
        render_figure("riesgo_por_nivel.png", "Porcentaje de registros estudiante-materia en riesgo según el semestre/nivel de la materia.")
    with col4:
        render_figure("riesgo_por_carrera.png", "Porcentaje de registros estudiante-materia en riesgo clasificado por carrera del alumno.")
        
    st.divider()
    st.markdown("### Incidencia de Repetición y Materias Complejas")
    col5, col6 = st.columns(2)
    with col5:
        render_figure("riesgo_por_repite.png", "Tasa de reprobación en registros estudiante-materia de primera cursada vs repitentes.")
    with col6:
        render_figure("top10_materias_riesgo.png", "Las 10 materias con mayor porcentaje de riesgo académico, considerando únicamente materias con al menos 30 registros.")
        
    st.divider()
    st.markdown("### Relación de Promedios Históricos (PPA / PPAC)")
    col7, col8 = st.columns(2)
    with col7:
        render_figure("ppa_vs_riesgo.png", "Distribución del Promedio Ponderado Acumulado (PPA) según riesgo.")
    with col8:
        render_figure("ppac_vs_riesgo.png", "Distribución de notas de avance académico (PPAC) según riesgo.")
