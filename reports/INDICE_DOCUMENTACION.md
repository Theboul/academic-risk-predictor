# 📑 Índice de Documentación — Sistema Predictivo de Riesgo Académico

Este archivo centraliza y describe todos los documentos disponibles del proyecto, su propósito y la audiencia a la que están dirigidos.

---

## 🗂️ Mapa de Documentos

```
modelo-predictivo/
├── README.md                                        ← Punto de entrada general
└── reports/
    ├── resumen_ejecutivo.md                         ← Lectura rápida para presentación/defensa
    ├── informe_evaluacion_modelos.md                ← Evaluación técnica detallada de modelos
    ├── reporte_validacion_tecnica_completo.md       ← Validación metodológica exhaustiva
    └── catalogo_graficos.md                         ← Descripción de cada gráfico y su método estadístico
```

---

## 📄 Descripción de Cada Documento

### 1. [README.md](../README.md)
**Audiencia**: Desarrolladores, evaluadores técnicos, cualquier persona que clone el repositorio.

**Contenido**:
- Descripción general del proyecto y su objetivo
- Estructura completa del repositorio actualizada
- Variables predictoras y variable objetivo
- Modelos evaluados y modelo ganador
- Instrucciones paso a paso para ejecutar el pipeline
- Advertencias metodológicas clave

---

### 2. [resumen_ejecutivo.md](resumen_ejecutivo.md)
**Audiencia**: Directores de proyecto, comités académicos, lectores no técnicos.

**Contenido**:
- Hallazgos principales del dataset académico histórico 2017
- Análisis complementario de la encuesta de uso de IA
- Métricas clave del modelo ganador (Recall, Precision, F1)
- Descripción del módulo de estimación individual (simulador)
- Recomendaciones de intervención académica
- Advertencias sobre dominancia de `repite_materia_binaria` y alcance de la encuesta

**Cuándo leerlo**: Antes de una presentación, defensa académica o para tener una visión rápida de resultados.

---

### 3. [informe_evaluacion_modelos.md](informe_evaluacion_modelos.md)
**Audiencia**: Evaluadores técnicos de ML, tutores o directores del proyecto, revisores metodológicos.

**Contenido**:
- Confirmaciones de aislamiento de variables (anti data leakage)
- Tablas cruzadas de `repite_materia_binaria` vs `riesgo_academico`
- Comparativa de 6 modelos (base vs alternativo) con métricas completas
- Análisis de sobreajuste (Train vs Test)
- Justificación de la selección del modelo ganador (priorización del Recall)
- Análisis de importancia de variables (detallada y agrupada)
- Reportes de clasificación individuales por modelo

**Cuándo leerlo**: Para validar decisiones de modelado, justificar la elección del clasificador o comprender la dependencia sobre la variable de repitencia.

---

### 4. [reporte_validacion_tecnica_completo.md](reporte_validacion_tecnica_completo.md)
**Audiencia**: Revisores científicos, evaluadores de rigor metodológico, comités de tesis.

**Contenido**:
- Auditoría completa del dataset académico (registros, nulos, tipos de datos)
- Validación de la variable objetivo `riesgo_academico`
- Confirmación de fuga de información (Data Leakage Prevention)
- Validación detallada de `repite_materia_binaria` con tablas cruzadas
- Comparativa base vs alternativo con todas las métricas
- Validación de la partición Train/Test (`GroupShuffleSplit`)
- Validación cruzada `GroupKFold` con estabilidad por pliegues
- Análisis de sobreajuste (Overfitting)
- Matriz de confusión e interpretación operativa
- Auditoría de todos los gráficos académicos y de encuesta
- Advertencias de alcance del instrumento de encuesta
- Uso de correlación de Spearman (justificación metodológica)
- Separación temporal y metodológica entre datasets
- Conclusiones de cierre con evaluación de cada aspecto

**Cuándo leerlo**: Para una revisión exhaustiva del rigor científico del proyecto o como respaldo de una defensa metodológica.

---

## 📊 Archivos de Datos de Soporte

| Archivo | Descripción |
|---|---|
| [metricas_modelos.csv](metricas_modelos.csv) | Tabla CSV con métricas de los 6 modelos evaluados |
| [reglas_decision_tree.txt](reglas_decision_tree.txt) | Reglas de texto del árbol de decisión ganador |
| [figures/](figures/) | Carpeta con los 14+ gráficos generados automáticamente |

---

## 🔄 Flujo de Generación de Documentos

Todos los reportes en `reports/` (excepto `reporte_validacion_tecnica_completo.md`) son **generados automáticamente** al ejecutar el pipeline:

```powershell
python scripts/run_full_pipeline.py
```

El `reporte_validacion_tecnica_completo.md` es un documento de auditoría **curado manualmente** que complementa los reportes generados automáticamente.

---

## 📌 Jerarquía de Lectura Recomendada

```
1. README.md                              → Contexto general y ejecución
        ↓
2. resumen_ejecutivo.md                   → Hallazgos y recomendaciones
        ↓
3. informe_evaluacion_modelos.md          → Detalle técnico de ML
        ↓
4. reporte_validacion_tecnica_completo.md → Validación metodológica total
```
