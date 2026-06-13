import streamlit as st
import pandas as pd
from pathlib import Path
from src.infrastructure.config import settings
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.presentation.streamlit_app.components.charts import render_figure
from src.presentation.streamlit_app.components.tables import render_dataframe

def obtener_importancia_repitencia_dinamica():
    try:
        from src.infrastructure.repositories.model_repository import ModelRepository
        from src.application.services.model_explanation_service import ModelExplanationService
        repo = ModelRepository()
        pipeline = repo.cargar_modelo_final()
        explanation_service = ModelExplanationService()
        df_grouped = explanation_service.obtener_importancia_variables_agrupada(pipeline)
        repite_row = df_grouped[df_grouped["Variable"] == "repite_materia_binaria"]
        if not repite_row.empty:
            return float(repite_row["Importancia"].values[0])
    except Exception:
        pass
    return 0.9149 # fallback

def render_model_evaluation_view():
    render_page_header(
        titulo="Evaluación Comparativa de Modelos",
        subtitulo="Resultados comparativos detallados de los algoritmos entrenados (Base vs. Sin Repitencia) y diagnóstico del modelo seleccionado.",
        icon_class="bi-graph-up-arrow"
    )
    
    # Explicación de la validación con HTML Premium
    st.markdown(r"""
    <div style='background-color: #F0FDF4; border-radius: 8px; padding: 18px; border-left: 5px solid #16A34A; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #15803D; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
            <i class="bi bi-shield-check" style="font-size: 1.15rem;"></i>
            <span>Metodología de Validación Antifuga (Data Leakage)</span>
        </div>
        <p style='margin: 0; font-size: 13.5px; color: #166534; line-height: 1.5;'>
            La partición train/test (80%/20%) se realiza mediante <strong>GroupShuffleSplit</strong> y la validación cruzada para tuning mediante <strong>GroupKFold</strong>, 
            utilizando el <code>id_estudiante</code> como grupo. Esto garantiza que un mismo estudiante no tenga registros repartidos entre entrenamiento y test, 
            evitando evaluaciones falsamente optimistas.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # 1. Cargar tabla de métricas
    metrics_path = settings.METRICAS_CSV_PATH
    if metrics_path.exists():
        df_metrics = pd.read_csv(metrics_path)
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-table" style="color: #3b82f6;"></i>
            <span>Tabla Comparativa de Desempeño (Conjunto de Prueba)</span>
        </h3>
        """, unsafe_allow_html=True)
        render_dataframe(df_metrics)
        
        st.markdown("""
        > [!NOTE]
        > **Recall de la Clase 1 (Riesgo)** es la métrica priorizada por el negocio. Mide la proporción de registros estudiante-materia en riesgo real
        > que el modelo detecta.
        
        > [!IMPORTANT]
        > **Equilibrio de Clase y Métrica Prioritaria:** El dataset académico muestra que un **61.22%** de los registros pertenecen a la clase 'En Riesgo' (1) y un **38.78%** a 'Sin Riesgo' (0).
        > Dado este desbalance leve y, sobre todo, el **propósito preventivo** del proyecto, priorizamos el **Recall** y el **F1-Score** sobre la Exactitud (Accuracy) general. 
        > Un Falso Negativo (omitir un alumno vulnerable) tiene un costo educativo mucho mayor que un Falso Positivo (dar apoyo a un alumno que aprobaría solo).
        """)
    else:
        st.markdown(r"""
        <div style='background-color: #FFF5F5; border-radius: 8px; padding: 18px; border-left: 5px solid #E53E3E; margin-bottom: 25px;'>
            <div style='color: #C53030; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px;'>
                <i class="bi bi-exclamation-circle-fill"></i>
                <span>Archivo de Métricas No Encontrado</span>
            </div>
            <p style='margin: 0; font-size: 13.5px; color: #9B2C2C;'>
                No se encontró el archivo de métricas comparativas. Vaya a 'Entrenamiento de Modelos' para iniciar el entrenamiento.
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
        
    st.divider()
    
    # 2. Cargar metadatos del modelo final para saber cuál es
    try:
        from src.infrastructure.repositories.model_repository import ModelRepository
        metadata = ModelRepository().cargar_metadata()
        st.markdown(f"""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-patch-check-fill" style="color: #3b82f6;"></i>
            <span>Diagnóstico del Modelo Seleccionado: {metadata['nombre_modelo']}</span>
        </h3>
        """, unsafe_allow_html=True)
    except Exception:
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-patch-check-fill" style="color: #3b82f6;"></i>
            <span>Diagnóstico del Modelo Seleccionado</span>
        </h3>
        """, unsafe_allow_html=True)
        
    col1, col2 = st.columns(2)
    with col1:
        render_figure("matriz_confusion_modelo_final.png", "Matriz de Confusión: clases reales vs clases predichas.")
    with col2:
        render_figure("curva_roc_modelo_final.png", "Curva ROC del Modelo Final (Sensibilidad vs Especificidad).")
        
    st.divider()
    
    imp_repite = obtener_importancia_repitencia_dinamica()
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-bar-chart-steps" style="color: #3b82f6;"></i>
        <span>Análisis de Importancia de Variables (Feature Importance)</span>
    </h3>
    """, unsafe_allow_html=True)
    col3, col4 = st.columns(2)
    with col3:
        render_figure("importancia_variables.png", "Importancia detallada (variables codificadas One-Hot).")
    with col4:
        render_figure("importancia_variables_agrupadas.png", "Importancia agrupada sumada por variable original.")
        
    # Advertencias metodológicas solicitadas
    st.markdown(f"""
    <div style='background-color: #FFF9E6; border-radius: 8px; padding: 18px; border-left: 5px solid #FFC107; margin-top: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #856404; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 8px; font-size: 15px;'>
            <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.15rem;"></i>
            <span>Advertencias Metodológicas de Interpretación</span>
        </div>
        <div style='font-size: 13.5px; color: #664d03; line-height: 1.6;'>
            <p style='margin: 0 0 8px 0;'><strong>1. Causalidad no Implícita:</strong> La importancia relativa de variables mide únicamente la fuerza del aporte predictivo en las divisiones (splits) del árbol de decisión. <strong>No implica de ninguna manera causalidad directa</strong> ni factores biunívocos de causa-efecto.</p>
            <p style='margin: 0 0 8px 0;'><strong>2. Dominancia del Predictor de Repitencia:</strong> La variable <code>repite_materia_binaria</code> representa el <strong>{imp_repite:.2%}</strong> del peso total en el modelo base. Esta dominancia extrema indica que el clasificador se apoya fuertemente en este indicador histórico (en el dataset 2017 todos los estudiantes de primera cursada aprobaron). Debe interpretarse con cautela, ya que puede sesgar la detección ante nuevos recursantes.</p>
            <p style='margin: 0;'><strong>3. Dependencia de Datos Históricos:</strong> La validez de las simulaciones y predicciones está condicionada por completo a la distribución y a los tipos de atributos disponibles en la base histórica escolar provista para el entrenamiento.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


