# 🎓 Sistema Predictivo de Riesgo Académico Estudiantil

> Proyecto de Ciencia de Datos e Investigación:
> **"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"**

El objetivo principal es implementar un sistema de analítica educativa con aprendizaje supervisado para **predecir el riesgo de reprobación** de un estudiante en una asignatura específica, basándose en registros históricos de 2017, y analizar de forma descriptiva y complementaria los hábitos de uso de IA reportados por estudiantes actuales.

---

## 📚 Índice de Documentación

| Documento | Descripción |
|---|---|
| [reports/resumen_ejecutivo.md](reports/resumen_ejecutivo.md) | Resumen de hallazgos, métricas principales y recomendaciones |
| [reports/informe_evaluacion_modelos.md](reports/informe_evaluacion_modelos.md) | Evaluación técnica detallada: métricas, matrices, importancia de variables |
| [reports/reporte_validacion_tecnica_completo.md](reports/reporte_validacion_tecnica_completo.md) | Validación completa: dataset, leakage, modelos base vs alternativo, encuesta |
| [README.md](README.md) | Este archivo: estructura, variables, instrucciones de ejecución |

---

## 📂 Estructura del Proyecto

El repositorio sigue una **arquitectura limpia (Clean Architecture)** organizada en capas:

```text
modelo-predictivo/
│
├── data/
│   ├── raw/
│   │   ├── dataset_2017.csv                     # Dataset académico histórico (registros estudiante-materia)
│   │   └── dataset_encuesta_ia_modelo.csv        # Respuestas de encuesta sobre hábitos y uso de IA
│   │
│   └── processed/
│       ├── dataset_academico_completo_limpio.csv  # Dataset académico limpio (sin filtros de modelo)
│       ├── dataset_academico_modelo.csv           # Dataset listo para entrenamiento (variables seleccionadas)
│       └── dataset_encuesta_ia_modelo.csv         # Encuesta depurada y codificada para análisis
│
├── models/
│   ├── modelo_logistic_regression.pkl            # Pipeline Regresión Logística (base, con repitencia)
│   ├── modelo_decision_tree.pkl                  # Pipeline Árbol de Decisión (base, con repitencia) ← Ganador
│   ├── modelo_random_forest.pkl                  # Pipeline Random Forest (base, con repitencia)
│   ├── modelo_logistic_regression_alt.pkl        # Pipeline LR alternativo (sin repite_materia_binaria)
│   ├── modelo_decision_tree_alt.pkl              # Pipeline DT alternativo (sin repite_materia_binaria)
│   ├── modelo_random_forest_alt.pkl              # Pipeline RF alternativo (sin repite_materia_binaria)
│   ├── modelo_final.pkl                          # Copia del modelo ganador seleccionado
│   └── metadata_modelo.json                      # Metadatos del modelo final (nombre, métricas, fecha)
│
├── reports/
│   ├── figures/                                  # Gráficos generados automáticamente por el pipeline
│   ├── metricas_modelos.csv                      # Tabla comparativa de métricas (6 modelos)
│   ├── reglas_decision_tree.txt                  # Reglas del árbol de decisión exportadas en texto
│   ├── resumen_ejecutivo.md                      # ← Resumen para presentación y defensa
│   ├── informe_evaluacion_modelos.md             # ← Evaluación técnica detallada
│   └── reporte_validacion_tecnica_completo.md    # ← Validación metodológica completa
│
├── scripts/
│   ├── run_full_pipeline.py                      # Ejecuta el pipeline completo (pasos 1 al 4)
│   ├── run_prepare_academic.py                   # Solo preprocesamiento del dataset académico
│   ├── run_prepare_survey.py                     # Solo preprocesamiento de la encuesta
│   ├── run_train_models.py                       # Solo entrenamiento de modelos
│   ├── run_evaluate_models.py                    # Solo evaluación de modelos
│   └── run_generate_reports.py                   # Solo generación de gráficos y reportes
│
├── src/
│   ├── domain/
│   │   └── rules/academic_risk_rules.py          # Reglas de negocio: umbral de riesgo (nota < 51)
│   │
│   ├── application/
│   │   ├── use_cases/                            # Casos de uso orquestadores
│   │   │   ├── prepare_academic_dataset.py       # Limpieza y construcción del target
│   │   │   ├── prepare_survey_dataset.py         # Procesamiento y perfilado de la encuesta
│   │   │   ├── train_models.py                   # Entrenamiento de los 6 modelos (base + alternativo)
│   │   │   ├── evaluate_models.py                # Cálculo de métricas y exportación a CSV
│   │   │   ├── select_best_model.py              # Selección automática por Recall máximo
│   │   │   ├── generate_reports.py               # Orquestador de gráficos e informes
│   │   │   └── predict_academic_risk.py          # Inferencia individual y recomendaciones
│   │   │
│   │   └── services/
│   │       ├── chart_service.py                  # Generación de los 14 gráficos del sistema
│   │       ├── model_training_service.py         # Pipeline de preprocesamiento + clasificador
│   │       └── model_explanation_service.py      # Importancia de variables agrupada
│   │
│   ├── infrastructure/
│   │   ├── config/settings.py                    # Rutas centralizadas y constantes globales
│   │   ├── repositories/                         # Acceso a datos (CSV, modelos .pkl)
│   │   └── ml/pipelines.py                       # Construcción de pipelines sklearn
│   │
│   └── presentation/
│       └── streamlit_app/
│           ├── layout.py                         # Sidebar, navegación y estructura principal
│           ├── components/                       # Componentes reutilizables (header, charts, tables)
│           └── views/
│               ├── home_view.py                  # Inicio: contexto del proyecto y métricas dinámicas
│               ├── academic_data_view.py         # EDA del dataset académico 2017
│               ├── survey_analysis_view.py       # Análisis descriptivo de la encuesta de IA
│               ├── methodology_view.py           # Descripción metodológica del sistema
│               ├── model_training_view.py        # Interfaz de entrenamiento desde la app
│               ├── model_evaluation_view.py      # Comparativa de modelos y diagnóstico
│               ├── prediction_view.py            # Simulador de estimación individual de riesgo
│               └── reports_view.py              # Acceso a reportes generados
│
├── app.py                                        # Punto de entrada de la aplicación Streamlit
├── requirements.txt                              # Dependencias del proyecto
└── README.md                                     # Este archivo
```

---

## 📊 Especificación del Modelo

### Variable Objetivo

`riesgo_academico` — clasificación binaria calculada desde la calificación final:

| Valor | Condición | Significado |
|---|---|---|
| `1` | `nota_final < 51` | En riesgo académico (reprobado) |
| `0` | `nota_final >= 51` | Sin riesgo académico (aprobado) |

### Variables Predictoras

| Variable | Tipo | Descripción |
|---|---|---|
| `carrera_alumno` | Categórica | Carrera del alumno |
| `codigo_materia` | Categórica | Código identificador de la asignatura |
| `nivel_materia` | Numérica (ordinal) | Semestre al que pertenece la materia (1–9) |
| `repite_materia_binaria` | Binaria | 1 = repitente, 0 = primera cursada |
| `ppa` | Numérica continua | Promedio Ponderado Acumulado del alumno |
| `ppac` | Numérica continua | Promedio de Avance Académico (PPAC) |

> [!WARNING]
> `repite_materia_binaria` concentra el **91.49%** del peso predictivo en el modelo ganador, como consecuencia de una asimetría estructural del dataset histórico 2017: ningún registro de primera cursada presenta reprobación. Esta dominancia debe tenerse en cuenta al interpretar las predicciones.

### Modelos Evaluados

Se entrenaron y evaluaron **6 modelos** en total (3 algoritmos × 2 configuraciones):

| Configuración | Algoritmos |
|---|---|
| **Base** (con `repite_materia_binaria`) | Regresión Logística, Árbol de Decisión ✅, Random Forest |
| **Alternativo** (sin `repite_materia_binaria`) | Regresión Logística, Árbol de Decisión, Random Forest |

**Modelo ganador**: **Decision Tree (Base)** — seleccionado por maximizar el Recall de la clase Riesgo (**99.51%**) con solo 6 falsos negativos en el conjunto de prueba.

---

## 🛠️ Instrucciones de Ejecución

### 1. Crear y activar el entorno virtual

```powershell
py -m venv .venv
.venv\Scripts\activate
```

### 2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 3. Ejecutar el pipeline completo

El script orquestador ejecuta los 4 pasos en secuencia (preparación académica → encuesta → entrenamiento → evaluación y reportes):

```powershell
python scripts/run_full_pipeline.py
```

O ejecutar cada paso por separado:

```powershell
python scripts/run_prepare_academic.py    # Paso 1: Preprocesar dataset académico
python scripts/run_prepare_survey.py      # Paso 2: Preprocesar encuesta de IA
python scripts/run_train_models.py        # Paso 3: Entrenar los 6 modelos
python scripts/run_generate_reports.py   # Paso 4: Generar gráficos e informes
```

### 4. Iniciar la aplicación Streamlit

```powershell
streamlit run app.py
```

La aplicación estará disponible en: `http://localhost:8501`

---

## ⚠️ Advertencias Metodológicas

> [!WARNING]
> 1. **Fuga de Información (Data Leakage)**: `nota_final` se usa exclusivamente para construir el target `riesgo_academico` y luego se elimina del conjunto de entrenamiento `X`. Incluirla en los predictores inflaría artificialmente las métricas al 100%.
> 2. **Aislamiento de `id_estudiante`**: Se usa únicamente como variable de agrupación en `GroupShuffleSplit` y `GroupKFold` para evitar que registros del mismo alumno aparezcan en entrenamiento y prueba simultáneamente.
> 3. **Separación de Datasets**: El dataset de encuesta de IA y el dataset académico histórico se procesan y analizan de forma completamente independiente. No se mezclan en el entrenamiento del modelo principal.
> 4. **No Causalidad**: El modelo identifica asociaciones estadísticas y patrones empíricos. No debe interpretarse como demostración de relaciones causales directas entre las variables y el riesgo académico.
> 5. **Temporalidad**: La encuesta refleja hábitos actuales (2025–2026), mientras que el dataset de rendimiento es histórico (2017). Las conclusiones cruzadas entre ambos deben enmarcarse en sus contextos temporales respectivos.
> 6. **Carácter del Simulador**: El módulo de estimación individual funciona como un simulador orientativo basado en datos históricos. No constituye un sistema institucional en tiempo real ni reemplaza el juicio académico docente.
