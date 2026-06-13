import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.cards import render_info_card

def render_home_view():
    render_page_header(
        "🎓 Sistema Predictivo de Riesgo Académico Estudiantil",
        "Analítica educativa y Machine Learning para la detección temprana y prevención de la reprobación."
    )
    
    st.markdown("""
    Este sistema es una herramienta avanzada orientada a coordinadores y tutores universitarios, diseñada para estimar de manera proactiva la condición de riesgo de reprobación de los estudiantes en materias específicas.
    
    ### Objetivos del Proyecto
    1. **Identificación Preventiva**: Predecir si un alumno tiene riesgo de reprobación (<51) antes de finalizar el periodo.
    2. **Intervención Guiada**: Proveer recomendaciones personalizadas de tutoría basadas en reglas lógicas de negocio.
    3. **Análisis de Impacto de IA**: Explorar a través de encuestas estudiantiles la relación descriptiva del uso de la Inteligencia Artificial con el rendimiento y la motivación.
    """)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        render_info_card(
            "📊 Datos Históricos Académicos",
            "Base de datos de la gestión 2017 con registros de rendimiento escolar (carrera, materia, nivel, notas, repitencias, PPA, PPAC). Utilizado para entrenar y validar los modelos predictivos principales.",
            color_borde="#2A9D8F"
        )
    with col2:
        render_info_card(
            "🤖 Datos de Encuesta de IA",
            "Encuesta complementaria que asocia la autopercepción de riesgo escolar con factores externos como la frecuencia de uso de IA, el nivel de dependencia autodeclarado, la motivación y la asistencia a clases.",
            color_borde="#E76F51"
        )
