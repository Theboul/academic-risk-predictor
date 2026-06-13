import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.application.use_cases.train_models import TrainModels
from src.application.use_cases.generate_reports import GenerateReports

def render_model_training_view():
    render_page_header(
        titulo="Entrenamiento de Modelos",
        subtitulo="Interfaz interactiva para re-entrenar los modelos predictivos con optimización de hiperparámetros.",
        icon_class="bi-gear-fill"
    )
    
    st.markdown("""
    Esta sección le permite ejecutar el pipeline de entrenamiento. El sistema realizará las siguientes acciones:
    1. Cargar el dataset procesado académico.
    2. Particionar los datos en **Entrenamiento (80%)** y **Prueba (20%)** agrupando por estudiante (`GroupShuffleSplit`) para evitar la fuga de información.
    3. Entrenar y optimizar mediante validación cruzada y búsqueda en rejilla (`GridSearchCV`) los siguientes modelos:
       - **Regresión Logística** (como modelo lineal base)
       - **Árbol de Decisión** (para explicabilidad de reglas claras)
       - **Random Forest** (modelo de ensamble de producción)
    4. Seleccionar de forma autónoma el mejor modelo según el Recall de la clase 1 (Riesgo) y guardarlo como modelo de producción.
    5. Re-generar automáticamente las métricas, reportes técnicos y gráficos diagnósticos.
    """)
    
    st.markdown(r"""
    <div style='background-color: #EBF8FF; border-radius: 8px; padding: 15px; border-left: 5px solid #3182CE; margin-bottom: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #2B6CB0; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 5px; font-size: 14.5px;'>
            <i class="bi bi-info-circle-fill" style="font-size: 1.1rem;"></i>
            <span>Nota de Rendimiento</span>
        </div>
        <p style='margin: 0; font-size: 13px; color: #2D3748; line-height: 1.5;'>
            Este proceso realiza una búsqueda sistemática de parámetros (Grid Search), lo cual toma algunos segundos.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("Iniciar Pipeline de Entrenamiento", width="stretch", type="primary"):
        with st.spinner("Ejecutando entrenamiento y validación cruzada..."):
            try:
                # 1. Ejecutar TrainModels
                train_uc = TrainModels()
                train_uc.ejecutar()
                
                # 2. Ejecutar GenerateReports (que internamente ejecuta EvaluateModels y SelectBestModel)
                reports_uc = GenerateReports()
                reports_uc.ejecutar()
                
                st.success("¡Pipeline de entrenamiento y generación de informes completado exitosamente!")
                st.balloons()
            except Exception as e:
                st.error(f"Ocurrió un error al ejecutar el entrenamiento: {e}")
