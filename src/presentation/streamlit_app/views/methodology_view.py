import streamlit as st
from src.presentation.streamlit_app.components.page_header import render_page_header

def render_methodology_view():
    render_page_header(
        titulo="Metodología, Arquitectura y Ética",
        subtitulo="Detalles metodológicos del modelado, la arquitectura de software adoptada y directrices éticas.",
        icon_class="bi-book-fill"
    )
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-bezier2" style="color: #3b82f6;"></i>
        <span>1. Metodología de Ciencia de Datos y ML</span>
    </h3>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    Para garantizar la validez predictiva y evitar problemas de sobreajuste o fuga de información, implementamos la siguiente metodología de entrenamiento:
    
    - **Evitar la Fuga de Información (Data Leakage)**: Dado que un estudiante (`id_estudiante`) puede cursar múltiples materias en el mismo periodo, no podemos hacer una división aleatoria tradicional (`train_test_split`). Si lo hiciéramos, registros de un mismo estudiante estarían en el conjunto de entrenamiento y prueba a la vez, falseando la precisión de generalización. En su lugar, aplicamos **`GroupShuffleSplit`**, garantizando que el 20% de los estudiantes seleccionados para el conjunto de prueba sean completamente invisibles para el entrenamiento.
    - **Optimización de Parámetros**: Empleamos **`GridSearchCV`** con una validación cruzada agrupada de 3 pliegues (`cv=gss`) sobre las combinaciones de hiperparámetros.
    - **Métrica de Negocio Prioritaria (Recall Clase 1)**: Para el ámbito de retención estudiantil, el costo de omitir a un estudiante en riesgo real (Falso Negativo) es extremadamente alto. Por lo tanto, el sistema selecciona de manera autónoma el modelo con el **mayor Recall** para la clase de riesgo y usa el **F1-Score** como criterio secundario ante empates.
    """)
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 25px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-layers-half" style="color: #3b82f6;"></i>
        <span>2. Estructura de Arquitectura Limpia (Clean Architecture)</span>
    </h3>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    El código ha sido re-estructurado en 4 capas desacopladas e independientes:
    1. **Dominio (`src/domain/`)**: Reglas de negocio puras (e.g. umbral de aprobación < 51, generador lógico de recomendaciones) y entidades de datos. Cero dependencias de frameworks o librerías externas.
    2. **Aplicación (`src/application/`)**: Casos de uso específicos (e.g., entrenar, evaluar, predecir) y servicios (como graficado y preprocesamiento).
    3. **Infraestructura (`src/infrastructure/`)**: Manejo de datos y persistencia (lectura/escritura CSV, serialización pkl de modelos y metadatos JSON).
    4. **Presentación (`src/presentation/`)**: Interfaz gráfica e interactiva de Streamlit, compuesta por componentes visuales reutilizables y vistas independientes de la lógica.
    """)
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 25px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-shield-shaded" style="color: #3b82f6;"></i>
        <span>3. Consideraciones Éticas y Uso Responsable</span>
    </h3>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    - **Soporte de Decisiones No Punitivo**: El modelo predictivo es una herramienta de **soporte a la decisión** y no debe utilizarse para tomar decisiones de forma punitiva o automatizada (como suspender la matrícula o negar inscripciones). Su propósito es exclusivamente guiar las tutorías y el acompañamiento docente preventivo.
    - **Sesgo en Algoritmos**: Los modelos reflejan comportamientos históricos del dataset 2017 y pueden contener sesgos inherentes de dicho periodo. Se aconseja una revisión periódica de los resultados con criterio docente humano calificado.
    """)
