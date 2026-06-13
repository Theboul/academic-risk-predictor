import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure

def render_survey_analysis_view():
    render_page_header(
        "🤖 Análisis Descriptivo - Encuesta sobre Uso de IA",
        "Resultados complementarios sobre hábitos de estudio, motivación, asistencia y la dependencia de IA estimada/calculada."
    )
    
    # Aclaración de que la encuesta no valida el modelo 2017
    st.warning(
        "⚠️ **Aclaración sobre Aislamiento de la Encuesta:**\n"
        "La encuesta actual se utiliza como diagnóstico complementario sobre hábitos, motivación, asistencia y dependencia de IA. "
        "No se utiliza como validación directa del modelo entrenado con datos históricos 2017, debido a que ambos datasets pertenecen "
        "a contextos temporales y metodológicos distintos."
    )
    
    st.markdown("### Hábitos y Perfil General de los Encuestados")
    col1, col2 = st.columns(2)
    with col1:
        render_figure("encuesta_frecuencia_uso_ia.png", "Frecuencia de uso declarada de herramientas de IA en el estudio.")
    with col2:
        render_figure("encuesta_distribucion_dependencia.png", "Grado de dependencia de IA estimado/calculado.")
        
    col3, col4 = st.columns(2)
    with col3:
        render_figure("encuesta_distribucion_motivacion.png", "Distribución de los niveles de motivación estudiantil.")
    with col4:
        render_figure("encuesta_distribucion_asistencia.png", "Niveles de asistencia reportados por los alumnos.")
        
    st.divider()
    st.markdown("### Relación con el Riesgo Académico Estimado en Encuesta")
    col5, col6 = st.columns(2)
    with col5:
        render_figure("encuesta_riesgo_por_dependencia_ia.png", "Riesgo académico estimado en encuesta según dependencia de IA estimada/calculada.")
    with col6:
        render_figure("encuesta_riesgo_por_asistencia.png", "Riesgo académico estimado en encuesta según nivel de asistencia.")
        
    col7, col8 = st.columns(2)
    with col7:
        render_figure("encuesta_riesgo_por_motivacion.png", "Riesgo académico estimado en encuesta según motivación.")
    with col8:
        render_figure("encuesta_riesgo_por_frecuencia_ia.png", "Riesgo académico estimado en encuesta según frecuencia de uso de IA.")
        
    st.divider()
    st.markdown("### Relación de Promedio General y Reprobación")
    col9, col10 = st.columns(2)
    with col9:
        render_figure("encuesta_distribucion_promedio.png", "Distribución del PPA declarado estimado en la encuesta.")
    with col10:
        render_figure("encuesta_reprobadas_vs_riesgo.png", "Relación de materias reprobadas acumuladas según riesgo académico estimado en encuesta.")
