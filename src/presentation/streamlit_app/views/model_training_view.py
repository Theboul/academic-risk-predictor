import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.application.use_cases.train_models import TrainModels
from src.application.use_cases.generate_reports import GenerateReports

def render_model_training_view():
    render_page_header(
        "⚙️ Entrenamiento de Modelos",
        "Interfaz interactiva para re-entrenar los modelos predictivos con optimización de hiperparámetros."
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
    
    st.info("Nota: Este proceso realiza una búsqueda sistemática de parámetros (Grid Search), lo cual toma unos segundos.")
    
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
