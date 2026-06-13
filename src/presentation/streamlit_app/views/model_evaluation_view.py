import streamlit as st
import pandas as pd
from pathlib import Path
from src.infrastructure.config import settings
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure
from src.presentation.streamlit_app.components.tables import render_dataframe

def render_model_evaluation_view():
    render_page_header(
        "📈 Evaluación Comparativa de Modelos",
        "Resultados comparativos detallados de los algoritmos entrenados (Base vs. Sin Repitencia) y diagnóstico del modelo seleccionado."
    )
    
    # Explicación de la validación
    st.info(
        "🔒 **Metodología de Validación Antifuga (Data Leakage):**\n"
        "La partición train/test (80%/20%) se realiza mediante **GroupShuffleSplit** y la validación cruzada para tuning mediante **GroupKFold**, "
        "utilizando el `id_estudiante` como grupo. Esto garantiza que un mismo estudiante no tenga registros repartidos entre entrenamiento y test, "
        "evitando evaluaciones falsamente optimistas."
    )
    
    # 1. Cargar tabla de métricas
    metrics_path = settings.METRICAS_CSV_PATH
    if metrics_path.exists():
        df_metrics = pd.read_csv(metrics_path)
        st.markdown("### Tabla Comparativa de Desempeño (Conjunto de Prueba)")
        render_dataframe(df_metrics)
        
        st.markdown("""
        > [!NOTE]
        > **Recall de la Clase 1 (Riesgo)** es la métrica priorizada por el negocio. Mide la proporción de registros estudiante-materia en riesgo real
        > que el modelo detecta.
        
        > [!IMPORTANT]
        > **Interpretación de Falsos Negativos:** Un falso negativo representa un registro en riesgo (reprobará con nota < 51) que el modelo clasifica erróneamente como seguro.
        > Para el sistema predictivo, este es el error más costoso: implica que el estudiante vulnerable no será detectado ni recibirá la tutoría oportuna.
        > Por lo tanto, justificamos la selección del modelo final por su capacidad de minimizar los falsos negativos (optimizar Recall).
        """)
    else:
        st.warning("No se encontró el archivo de métricas comparativas. Vaya a 'Entrenamiento de Modelos' para iniciar el entrenamiento.")
        return
        
    st.divider()
    
    # 2. Cargar metadatos del modelo final para saber cuál es
    try:
        from src.infrastructure.repositories.model_repository import ModelRepository
        metadata = ModelRepository().cargar_metadata()
        st.markdown(f"### Diagnóstico del Modelo Seleccionado: **{metadata['nombre_modelo']}**")
    except Exception:
        st.markdown("### Diagnóstico del Modelo Seleccionado")
        
    col1, col2 = st.columns(2)
    with col1:
        render_figure("matriz_confusion_modelo_final.png", "Matriz de Confusión: clases reales vs clases predichas.")
    with col2:
        render_figure("curva_roc_modelo_final.png", "Curva ROC del Modelo Final (Sensibilidad vs Especificidad).")
        
    st.divider()
    st.markdown("### Análisis de Importancia de Variables (Feature Importance)")
    col3, col4 = st.columns(2)
    with col3:
        render_figure("importancia_variables.png", "Importancia detallada (variables codificadas One-Hot).")
    with col4:
        render_figure("importancia_variables_agrupadas.png", "Importancia agrupada sumada por variable original.")

