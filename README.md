# Sistema Predictivo de Riesgo Académico Estudiantil

Este proyecto forma parte del desarrollo de investigación: **"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"**.

El objetivo principal es implementar un sistema de analítica educativa y aprendizaje supervisado para predecir si un estudiante se encuentra en **riesgo académico** de reprobar una asignatura, basándose en registros históricos del año 2017.

---

## 📂 Estructura del Proyecto

El repositorio está organizado bajo una arquitectura modular y limpia para facilitar la reproducibilidad y el mantenimiento:

```text
modelo_riesgo_academico/
│
├── data/
│   ├── raw/
│   │   ├── dataset_academico_2017.csv      # Dataset académico original (histórico 2017)
│   │   └── dataset_encuesta_ia.csv          # Respuestas de encuesta sobre uso de IA
│   │
│   ├── processed/
│   │   ├── dataset_academico_modelo.csv     # Dataset académico listo para entrenamiento
│   │   └── dataset_encuesta_limpio.csv      # Encuesta depurada y codificada
│
├── models/
│   ├── pipeline_logistic_regression.pkl     # Tubería entrenada (Regresión Logística - Base)
│   ├── pipeline_decision_tree.pkl           # Tubería entrenada (Árbol de Decisión - Explicativo)
│   └── pipeline_random_forest.pkl           # Tubería entrenada (Random Forest - Principal)
│
├── reports/
│   ├── metricas_modelos.csv                 # Tabla comparativa de métricas de prueba
│   ├── resumen_modelo.txt                   # Informe técnico detallado de resultados
│   └── figures/                             # Gráficos y análisis visuales generados
│
├── src/
│   ├── config.py                            # Rutas centralizadas y constantes globales
│   ├── generar_datos_sinteticos.py          # [Utilidad] Generador de datos simulados realistas
│   ├── preparar_datos.py                    # Validación y limpieza del dataset académico
│   ├── entrenar_modelo.py                   # Ajuste y serialización de modelos con Pipelines
│   ├── evaluar_modelo.py                    # Cálculo de métricas e informe de performance
│   ├── graficos.py                          # Generación automática de gráficos requeridos
│   ├── predecir.py                          # Función de inferencia con reglas de recomendación
│   └── procesar_encuesta.py                 # Limpieza, codificación y graficado de la encuesta
│
├── app.py                                   # Aplicación interactiva en Streamlit
├── requirements.txt                         # Dependencias requeridas del sistema
└── README.md                                # Documentación general (este archivo)
```

---

## 📊 Especificación del Modelo de Machine Learning

### 1. Variables del Sistema

*   **Variable Objetivo (`riesgo_academico`)**: Clasificación binaria calculada directamente desde la calificación final:
    *   `1 (Riesgo Alto)`: Si `nota_final` < 51 (Reprobado)
    *   `0 (Riesgo Bajo)`: Si `nota_final` >= 51 (Aprobado)
*   **Variables Predictoras**:
    *   `carrera_alumno` (Categoría)
    *   `codigo_materia` (Categoría)
    *   `nivel_materia` (Numérica - Semestre)
    *   `repite_materia` (Binaria)
    *   `ppa` (Numérica - Promedio Ponderado Acumulado)
    *   `ppac` (Numérica - Promedio acumulado de avance académico)

### 2. Modelos de IA Evaluados

1.  **Regresión Logística (Logistic Regression)**: Utilizada como modelo base de referencia para comparaciones lineales.
2.  **Árbol de Decisión (Decision Tree Classifier)**: Utilizado con fines explicativos (`max_depth=5`) para facilitar la interpretación visual de reglas de negocio simples.
3.  **Random Forest Classifier**: Modelo principal para producción (`n_estimators=200`). Se seleccionó por su alta robustez frente al sobreajuste y su habilidad de capturar complejas relaciones no lineales entre las calificaciones y las variables de rendimiento.

---

## 🛠️ Instrucciones de Ejecución

Para iniciar y ejecutar de forma completa el sistema predictivo en su computadora, siga estos pasos:

### 1. Clonar o acceder al Workspace y configurar el Entorno Virtual
Abra su terminal (PowerShell o CMD en Windows) en la raíz del proyecto y cree un entorno virtual para aislar las dependencias:

```powershell
# Crear entorno virtual (.venv)
py -m venv .venv

# Activar el entorno virtual
.venv\Scripts\activate
```

### 2. Instalar las Dependencias
Instale los paquetes de Python necesarios especificados en `requirements.txt`:

```powershell
pip install -r requirements.txt
```

### 3. Generar Datos Sintéticos (Opcional - Para Pruebas Iniciales)
Si su workspace está vacío o desea probar el sistema de inmediato con datos simulados altamente realistas, ejecute el generador:

```powershell
python src/generar_datos_sinteticos.py
```

### 4. Ejecutar el Procesamiento y Preparación de Datos
Este script cargará el archivo `dataset_academico_2017.csv` desde `data/raw/`, validará tipos, rangos y guardará el dataset de modelamiento:

```powershell
python src/preparar_datos.py
```

### 5. Procesar la Encuesta de Uso de IA
Este script depurará de forma separada las respuestas de hábitos de estudio y frecuencia de uso de Inteligencia Artificial:

```powershell
python src/procesar_encuesta.py
```

### 6. Entrenar los Modelos
Ajustará el preprocesamiento (`ColumnTransformer` con imputación por mediana para numéricas, e imputación constante + `OneHotEncoder` para categóricas) y entrenará los tres algoritmos:

```powershell
python src/entrenar_modelo.py
```

### 7. Evaluar Desempeño
Calcula las matrices de confusión, reportes de clasificación y genera la tabla de métricas y el archivo descriptivo:

```powershell
python src/evaluar_modelo.py
```

### 8. Generar los Gráficos del Informe
Produce automáticamente las 10 visualizaciones mínimas solicitadas (distribuciones, correlaciones, importancias y matrices de confusión) en `reports/figures/`:

```powershell
python src/graficos.py
```

### 9. Lanzar la Aplicación Streamlit
Inicie la interfaz gráfica interactiva en su navegador local:

```powershell
streamlit run app.py
```

---

## ⚠️ Advertencias Metodológicas Cruciales

> [!WARNING]
> 1. **Prevención de Fuga de Información**: La calificación final (`nota_final`) del estudiante se utiliza **exclusivamente** para construir el target binario `riesgo_academico`. Luego de esto, se remueve completamente del conjunto de entrenamiento. Introducir `nota_final` en los predictores anularía la utilidad práctica del modelo ya que la calificación final no está disponible al inicio del periodo lectivo.
> 2. **Exclusión de Identificadores**: El identificador de alumno (`id_estudiante`) se omite de los predictores del modelo, dado que es una clave arbitraria que no aporta valor predictivo generalizable y causaría sobreajuste en el modelo.
> 3. **Separación de Encuesta e Histórico**: El dataset de la encuesta de uso de IA se analiza de forma descriptiva complementaria y se almacena por separado. Mezclar ambos datasets de forma directa en el entrenamiento del modelo principal sesgaría los resultados debido a la marcada diferencia en el tamaño muestral e histórico.
> 4. **No Causalidad**: El modelo identifica correlaciones y patrones empíricos fuertes asociados con el riesgo académico (por ejemplo, el efecto acumulativo de cursar una materia en condición de repitencia). No debe interpretarse en ningún caso como un demostrador de causalidad directa (es decir, el uso de IA no causa por sí mismo una baja o alza en la calificación sin mediar otras variables del entorno).
> 5. **Temporalidad de la Información**: La encuesta sobre hábitos de uso de IA refleja un contexto tecnológico contemporáneo (2026/actualidad), mientras que el dataset de rendimiento es histórico (2017), por lo que las conclusiones derivadas de ambos deben interpretarse dentro de sus marcos temporales respectivos.
