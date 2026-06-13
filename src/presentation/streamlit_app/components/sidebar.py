import streamlit as st

def render_sidebar() -> str:
    with st.sidebar:
        # Logo estilizado con HTML/CSS premium (libre de dependencias de red rotas)
        st.markdown("""
        <div style='text-align: center; padding: 10px 0; margin-bottom: 15px;'>
            <div style='background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%); width: 70px; height: 70px; border-radius: 16px; margin: 0 auto; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 10px rgba(59, 130, 246, 0.3);'>
                <i class="bi bi-mortarboard-fill" style="font-size: 36px; color: #ffffff; display: flex; align-items: center; justify-content: center;"></i>
            </div>
            <h2 style='color: #1e3a8a; font-size: 20px; font-weight: 700; margin-top: 12px; margin-bottom: 0;'>Riesgo Académico</h2>
            <p style='color: #64748b; font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.8px; margin-top: 4px; margin-bottom: 0;'>Science & Analytics</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.caption("MENÚ DE SECCIONES")
        paginas = {
            "home": "Inicio / Contexto",
            "academic_data": "Datos Académicos (EDA)",
            "survey_analysis": "Encuesta de Uso de IA",
            "model_training": "Entrenamiento de Modelos",
            "model_evaluation": "Evaluación Comparativa",
            "prediction": "Estimación Individual",
            "reports": "Reportes y Descargas",
            "methodology": "Metodología y Ética"
        }
        
        seleccion = st.radio(
            "Seleccione una sección:",
            options=list(paginas.keys()),
            format_func=lambda x: paginas[x]
        )
        
        st.divider()
        st.markdown("""
        **Proyecto**: 
        *"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"*
        """)
        st.divider()
        st.caption("Desarrollado con Python, Scikit-Learn y Streamlit bajo Clean Architecture.")
        
        return seleccion
