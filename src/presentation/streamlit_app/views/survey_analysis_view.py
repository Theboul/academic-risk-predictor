import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure

def render_survey_analysis_view():
    render_page_header(
        titulo="Análisis Descriptivo - Encuesta sobre Uso de IA",
        subtitulo="Resultados y asociaciones descriptivas sobre hábitos de estudio, motivación, asistencia y la dependencia de IA estimada/calculada.",
        icon_class="bi-robot"
    )
    
    # 1. Aclaraciones metodológicas y aviso de variables excluidas en HTML Premium
    st.markdown(r"""
    <div style='background-color: #FFF9E6; border-radius: 8px; padding: 18px; border-left: 5px solid #FFC107; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #856404; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
            <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
            <span>Aclaración sobre Aislamiento de la Encuesta</span>
        </div>
        <p style='margin: 0; font-size: 13.5px; color: #664d03; line-height: 1.5;'>
            La encuesta actual se utiliza únicamente como un diagnóstico descriptivo sobre hábitos declarados por los estudiantes. 
            No se mezcla con el dataset histórico de 2017 ni se emplea para validar los modelos predictivos principales, debido a diferencias temporales y de muestreo. 
            <strong>Los patrones observados indican asociación descriptiva y percepción, no relaciones causales de causa y efecto.</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(r"""
    <div style='background-color: #EBF8FF; border-radius: 8px; padding: 18px; border-left: 5px solid #3182CE; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #2B6CB0; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
            <i class="bi bi-info-circle-fill" style="font-size: 1.1rem;"></i>
            <span>Nota sobre el Alcance del Instrumento</span>
        </div>
        <p style='margin: 0; font-size: 13.5px; color: #2D3748; line-height: 1.5;'>
            Se hace constar que la encuesta recopilada <strong>no contiene preguntas</strong> sobre herramientas de IA específicas (ej. ChatGPT, Gemini), 
            finalidades de uso (ej. resolver tareas, explicar temas), hábitos de verificación crítica, estrés académico, horas de sueño 
            ni percepciones cualitativas sobre el rendimiento. Por lo tanto, el análisis se restringe estrictamente a las variables de rendimiento, 
            asistencia, motivación y dependencia tecnológica autodeclaradas disponibles en el dataset.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    tab_perfil, tab_cruces, tab_correlacion = st.tabs([
        "Perfil de Uso y Hábitos",
        "Cruces y Hábitos de Estudio",
        "Correlaciones (Spearman) y Notas"
    ])
    
    with tab_perfil:
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-people-fill" style="color: #3b82f6;"></i>
            <span>Hábitos y Distribución de Perfiles de Uso de IA</span>
        </h3>
        """, unsafe_allow_html=True)
        st.markdown(
            "Se presenta la frecuencia declarada y la distribución de perfiles de uso construidos a partir "
            "de las respuestas de los estudiantes (clasificando el comportamiento en perfiles de uso bajo, "
            "moderado y alto según el grado de autonomía o dependencia reportado):"
        )
        col1, col2 = st.columns(2)
        with col1:
            render_figure("encuesta_frecuencia_uso_ia.png", "Frecuencia de uso declarada de herramientas de IA en el estudio.")
        with col2:
            render_figure("encuesta_perfil_uso_ia.png", "Distribución descriptiva de los perfiles de uso de IA.")
            
        col3, col4 = st.columns(2)
        with col3:
            render_figure("encuesta_distribucion_dependencia.png", "Grado de dependencia de IA estimado/calculado.")
        with col4:
            render_figure("encuesta_distribucion_motivacion.png", "Distribución de los niveles de motivación estudiantil.")
            
    with tab_cruces:
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-book-half" style="color: #3b82f6;"></i>
            <span>Hábitos de Estudio y Dependencia Tecnológica</span>
        </h3>
        """, unsafe_allow_html=True)
        st.markdown(
            "Asociaciones observadas entre el uso intensivo de Inteligencia Artificial y factores académicos. "
            "Estas distribuciones sugieren patrones de comportamiento estudiantil sin implicar causalidad:"
        )
        col5, col6 = st.columns(2)
        with col5:
            render_figure("encuesta_ia_vs_horas_estudio.png", "Horas de estudio semanales según la frecuencia de uso de IA.")
        with col6:
            render_figure("encuesta_ia_vs_dependencia.png", "Porcentaje acumulado de dependencia de IA según la frecuencia de uso.")
            
        col7, col8 = st.columns(2)
        with col7:
            render_figure("encuesta_riesgo_por_dependencia_ia.png", "Riesgo académico estimado en la encuesta según dependencia de IA.")
        with col8:
            render_figure("encuesta_riesgo_por_asistencia.png", "Riesgo académico estimado en la encuesta según nivel de asistencia.")
 
    with tab_correlacion:
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-grid-3x3-gap-fill" style="color: #3b82f6;"></i>
            <span>Correlaciones Multivariantes y Rendimiento Declarado</span>
        </h3>
        """, unsafe_allow_html=True)
        st.markdown(
            "A continuación se muestra el coeficiente de correlación de **Spearman** calculado entre las variables de la encuesta. "
            "Este coeficiente es el adecuado al tratarse de variables numéricas discretas y ordinales, y permite evaluar "
            "asociaciones direccionales sin asumir linealidad:"
        )
        
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        render_figure("encuesta_matriz_correlacion.png", "Matriz de Correlación de Spearman para variables de la encuesta.")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.write("")
        col9, col10 = st.columns(2)
        with col9:
            render_figure("encuesta_distribucion_promedio.png", "Distribución del PPA declarado estimado por los encuestados.")
        with col10:
            render_figure("encuesta_reprobadas_vs_riesgo.png", "Materias reprobadas acumuladas según riesgo académico estimado en encuesta.")

