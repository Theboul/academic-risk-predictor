# Guía de Inicio Rápido y Colaboración (INSTRUCTIONS.md)

Este documento contiene las instrucciones necesarias para levantar, ejecutar y colaborar en el proyecto **Sistema Predictivo de Riesgo Académico Estudiantil** desde cero una vez clonado el repositorio.

---

## 1. Archivos Externos Requeridos (Ignorados por Git)

Dado que por buenas prácticas de desarrollo, protección de datos y límites de tamaño no se guardan bases de datos pesadas ni serializaciones de modelos en Git, **deberás proveer a tus colaboradores los siguientes archivos por un canal externo** (Drive, Teams, correo, etc.) para que puedan correr el sistema en local:

### A. Datasets Crudos Originales (Obligatorio)
Deben colocarse exactamente en la ruta `data/raw/`:
1. **`data/raw/dataset_2017.csv`**: Historial académico de calificaciones y registros estudiante-materia del periodo 2017.
2. **`data/raw/dataset_encuesta_ia.csv`**: Respuestas recolectadas de la encuesta sobre autopercepción y hábitos de uso de IA.

> [!TIP]
> Con solo colocar estos dos archivos en su lugar, el colaborador puede ejecutar el pipeline completo de ciencia de datos para generar los datasets procesados, entrenar los modelos y renderizar los gráficos de forma local y automatizada.

### B. Modelos de Producción Pre-entrenados (Opcional - Para ejecución directa de Streamlit)
Si tus colaboradores desean levantar la interfaz interactiva de Streamlit **sin necesidad de re-entrenar y validar los modelos desde cero**, compárteles los archivos serializados de la carpeta `models/`:
*   `models/modelo_final.pkl`
*   `models/modelo_decision_tree.pkl`
*   `models/modelo_decision_tree_alt.pkl`
*   `models/modelo_logistic_regression.pkl`
*   `models/modelo_logistic_regression_alt.pkl`
*   `models/modelo_random_forest.pkl`
*   `models/modelo_random_forest_alt.pkl`
*   `models/pipeline_decision_tree.pkl`
*   `models/pipeline_logistic_regression.pkl`
*   `models/pipeline_random_forest.pkl`

---

## 2. Configuración Inicial del Entorno

Sigue estos pasos en la terminal de tu sistema operativo (posicionándote en la raíz del proyecto):

### 1. Crear el Entorno Virtual de Python
```bash
# En Windows/Linux/macOS
python -m venv .venv
```

### 2. Activar el Entorno Virtual
*   **Windows (PowerShell):**
    ```powershell
    .venv\Scripts\Activate.ps1
    ```
*   **Windows (CMD / Símbolo del Sistema):**
    ```cmd
    .venv\Scripts\activate.bat
    ```
*   **Linux / macOS:**
    ```bash
    source .venv/bin/activate
    ```

### 3. Instalar Dependencias
Instala los paquetes de Python requeridos (pandas, scikit-learn, streamlit, matplotlib, seaborn, etc.):
```bash
pip install -r requirements.txt
```

---

## 3. Comandos de Ejecución y Pipelines

### Ejecutar el Pipeline Completo (Recomendado)
Este comando ejecuta de manera secuencial la ingesta, limpieza de datos, entrenamiento del modelo base y del modelo alternativo sin repitencia, evaluación comparativa, generación de los 26 gráficos y la compilación de los informes técnicos:
```bash
python scripts/run_full_pipeline.py
```

### Ejecutar Tareas Individuales
Si deseas correr una fase específica de forma independiente:
*   **Preprocesar Datos Académicos**:
    ```bash
    python scripts/run_prepare_academic.py
    ```
*   **Preprocesar Datos de Encuesta**:
    ```bash
    python scripts/run_prepare_survey.py
    ```
*   **Entrenar y Guardar Modelos**:
    ```bash
    python scripts/run_train_models.py
    ```
*   **Generar Reportes Markdown y Gráficos**:
    ```bash
    python scripts/run_generate_reports.py
    ```

---

## 4. Levantar la Aplicación de Streamlit

Para iniciar el dashboard interactivo de análisis y estimador de riesgo académico:
```bash
streamlit run app.py
```
El servidor se iniciará localmente. Abre en tu navegador la siguiente dirección:
*   **Local URL**: `http://localhost:8501`

---

## 5. Estructura del Código (Clean Architecture)

El proyecto está organizado en 4 capas limpias y desacopladas en el directorio `src/` para facilitar la modularidad:
*   `src/domain/`: Entidades de datos del alumno y lógica pura del estimador (umbral de nota de aprobación y generador lógico de recomendaciones). No tiene dependencias de frameworks.
*   `src/application/`: Casos de uso (entrenamiento, predicciones, evaluación) y servicios de apoyo (generación y guardado de gráficos).
*   `src/infrastructure/`: Repositorios y configuraciones para persistencia local de datos en CSV y modelos en `.pkl`.
*   `src/presentation/`: Interfaz interactiva de Streamlit, compuesta por componentes visuales y páginas/vistas independientes.
