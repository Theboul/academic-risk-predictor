import streamlit as st

def render_sidebar() -> str:
    with st.sidebar:
        st.image("https://img.icons8.com/illustrations/external-local-education-back-to-school-pack-justicon/256/external-graduation-cap-local-education-back-to-school-pack-justicon.png", width=100)
        st.title("Riesgo Académico")
        
        st.markdown("### Navegación")
        paginas = {
            "home": "🏠 Inicio / Contexto",
            "academic_data": "📊 Datos Académicos (EDA)",
            "survey_analysis": "🤖 Encuesta de Uso de IA",
            "model_training": "⚙️ Entrenamiento de Modelos",
            "model_evaluation": "📈 Evaluación Comparativa",
            "prediction": "🔮 Estimación Individual",
            "reports": "📄 Reportes y Descargas",
            "methodology": "📚 Metodología y Ética"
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
