# Informe Técnico de Evaluación y Fortalecimiento de Modelos

Este documento presenta la evaluación y comparación rigurosa de los algoritmos entrenados para predecir el riesgo académico estudiantil a nivel de **registros estudiante-materia** utilizando el dataset histórico 2017, y detalla la validación y dependencia sobre la variable explicativa de repitencia.

---

## 1. Validaciones Críticas y de Fuga de Información (Data Leakage)

Se confirman explícitamente las siguientes reglas metodológicas aplicadas al modelado:
- **Exclusión de Nota Final**: La variable `nota_final` **NO** se utiliza como variable predictora. Solo se utilizó como umbral lógico para construir la variable objetivo `riesgo_academico` (riesgo = 1 si nota < 51, riesgo = 0 si nota >= 51) y luego fue descartada del conjunto de datos `X`.
- **Exclusión de Identificadores**: La variable `id_estudiante` **NO** entra al pipeline de entrenamiento de los modelos.
- **Exclusión de la Variable Objetivo**: La variable `riesgo_academico` **NO** se encuentra dentro de `X` (solo es `y`).
- **Eliminación de Redundancia Curricular**: La variable explicativa de texto `materia` fue descartada de `X` para evitar redundancias, empleándose únicamente la variable `codigo_materia` como predictor categórico codificado en One-Hot.
- **Exclusión de Atributos Temporales**: La variable `fecha_inscripcion` se mantiene fuera del modelo de clasificación para no alterar la generalización del desempeño.
- **Mapeo Binario de Repitencia**: Si un registro presentaba repeticiones múltiples en `repite_materia` (>1), se mapeó correctamente a `repite_materia_binaria = 1` (repitiendo) y `0` (primera cursada).

### Método de Partición y Validación Cruzada
La partición de datos para entrenamiento y prueba (80% / 20%) se realizó mediante **`GroupShuffleSplit`** agrupando por **`id_estudiante`** con semilla 42. Para la búsqueda de hiperparámetros (GridSearchCV) y validación cruzada de estabilidad, se utilizó **`GroupKFold`** (5 pliegues) en el desarrollo. 
- *Justificación*: El uso de `id_estudiante` como grupo en estas particiones evita que los registros de un mismo estudiante aparezcan simultáneamente en el conjunto de entrenamiento y en el de validación o prueba. Esto previene la fuga de información (data leakage) y asegura que las métricas reportadas reflejen la capacidad del modelo de generalizar ante nuevos estudiantes.

---

## 2. Validación de `repite_materia_binaria`

La variable `repite_materia_binaria` se mapeó estrictamente bajo la regla:
* `repite_materia_binaria = 1` si `repite_materia > 0` (el estudiante es repitente de la asignatura)
* `repite_materia_binaria = 0` si `repite_materia == 0` (el estudiante está en su primera cursada)

Se generaron las siguientes tablas cruzadas para analizar la correlación empírica con la variable de riesgo académico objetivo en todo el dataset histórico 2017:

### Tabla Cruzada Absoluta (Frecuencia Absoluta)
| Condición del Registro | Sin Riesgo (Nota >= 51) | En Riesgo (Nota < 51) | Total |
| --- | --- | --- | --- |
| Primera Cursada (0) | 2786 | 0 | 2786 |
| Repitente (1) | 1032 | 6028 | 7060 |
| Total | 3818 | 6028 | 9846 |


### Tabla Cruzada Porcentual (Normalizada por Índice / Frecuencia Relativa)
| Condición del Registro | Sin Riesgo (%) | En Riesgo (%) |
| --- | --- | --- |
| Primera Cursada (0) | 1.0000 | 0.0000 |
| Repitente (1) | 0.1462 | 0.8538 |


> [!NOTE]
> **Interpretación**: Los datos históricos reflejan una correlación perfecta entre la condición de primera cursada y la no reprobación (todos los registros con `repite_materia_binaria = 0` presentan `riesgo_academico = 0`). Por el contrario, los registros repitentes (`repite_materia_binaria = 1`) presentan una tasa de riesgo del **85.38%**. Esta asimetría extrema explica el alto peso que los modelos asocian a este predictor.

---

## 3. Comparación de Rendimiento: Con vs. Sin `repite_materia_binaria`

Para evaluar la dependencia de los modelos sobre la condición de repitencia y asegurar que el sistema no sufra un sesgo ciego en ausencia de esta variable, se entrenó un conjunto de modelos alternativos utilizando únicamente los predictores `carrera_alumno`, `codigo_materia`, `nivel_materia`, `ppa` y `ppac`.

### Tabla Comparativa de Métricas (Test Set)
| Algoritmo | Configuración | Accuracy Test | Precision (Riesgo) | Recall (Riesgo) | F1-Score (Riesgo) | ROC-AUC | Falsos Negativos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Decision Tree | Con Repitencia (Base) | 0.8979 | 0.8572 | 0.9951 | 0.9210 | 0.9262 | 6 |
| Decision Tree | Sin Repitencia (Alterno) | 0.7361 | 0.8174 | 0.7197 | 0.7655 | 0.8212 | 340 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Forest | Con Repitencia (Base) | 0.8944 | 0.8736 | 0.9629 | 0.9161 | 0.9350 | 45 |
| Random Forest | Sin Repitencia (Alterno) | 0.7819 | 0.8427 | 0.7815 | 0.8109 | 0.8613 | 265 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Logistic Regression | Con Repitencia (Base) | 0.8939 | 0.8735 | 0.9621 | 0.9157 | 0.9395 | 46 |
| Logistic Regression | Sin Repitencia (Alterno) | 0.7829 | 0.8517 | 0.7716 | 0.8097 | 0.8722 | 277 |
| --- | --- | --- | --- | --- | --- | --- | --- |


### Interpretación del Impacto de la Repitencia
- **Dependencia de la Variable**: Al eliminar `repite_materia_binaria`, los modelos experimentan una caída significativa en el Recall de riesgo. El Árbol de Decisión pasa de un Recall del **99.51%** (con 6 falsos negativos) al **71.97%** (con 340 falsos negativos). En Random Forest la caída es del **96.29%** al **78.15%**.
- **Importancia de la Comparación**: Esto demuestra que el modelo base depende fuertemente de la variable de repitencia como señal temprana. Sin embargo, el modelo alternativo sigue siendo útil: un Recall del **78.15%** en Random Forest sin repitencia confirma que las variables cuantitativas de avance (`ppa` y `ppac`) conservan poder predictivo relevante para perfiles de estudiantes sin historial de repitencia.

---

## 4. Comparación de Ajuste (Train vs Test) para Control de Sobreajuste

Esta tabla evalúa los modelos base para verificar la generalización:
| Modelo | Accuracy Train | Accuracy Test | Recall Train | Recall Test | F1 Train | F1 Test |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Logistic Regression | 0.8898 | 0.8939 | 0.9601 | 0.9621 | 0.9147 | 0.9157 |
| Decision Tree | 0.8962 | 0.8979 | 0.9950 | 0.9951 | 0.9219 | 0.9210 |
| Random Forest | 0.8935 | 0.8944 | 0.9678 | 0.9629 | 0.9180 | 0.9161 |


- **Decision Tree**: Muestra una estabilidad excelente con métricas de test muy cercanas al entrenamiento (Recall: 0.9951 en test vs 0.9950 en train; F1-Score: 0.9210 en test vs 0.9219 en train), descartando problemas de sobreajuste.

---

## 5. Modelo Ganador y Justificación del Recall de la Clase Riesgo

El modelo seleccionado como predictor final es **Decision Tree (Modelo Base)**.

- **Recall para la clase de riesgo (Clase 1)**: 0.9951
- **F1-Score para la clase de riesgo (Clase 1)**: 0.9210
- **Precision para la clase de riesgo (Clase 1)**: 0.8572
- **Accuracy Global**: 0.8979

### Interpretación de los Falsos Negativos y Justificación del Modelo
> [!IMPORTANT]
> Un **Falso Negativo (FN)** representa a un registro estudiante-materia que realmente está en riesgo académico alto (reprobará con nota < 51), pero el sistema clasifica erróneamente como seguro (Sin Riesgo). En el contexto preventivo de este sistema, un falso negativo es el error más costoso y peligroso: implica que el estudiante vulnerable pasará desapercibido y no recibirá el apoyo institucional ni la tutoría oportuna.
> Por ello, la justificación del modelo ganador prioriza el **Recall (Sensibilidad) de la clase Riesgo**, que minimiza activamente los Falsos Negativos (logrando tan solo 6 en el Árbol de Decisión base, frente a 46 de la Regresión Logística).

---

## 6. Análisis de Importancia de Variables (Feature Importance)

### Importancia Detallada de Variables (One-Hot Encoded)
| Rango | Variable Detallada | Importancia Relativa |
| :---: | :--- | :---: |
| 1 | Materia Repetida (Sí/No) | 0.9149 |
| 2 | ppac | 0.0751 |
| 3 | Materia: INF221 | 0.0067 |
| 4 | Materia: FIS100 | 0.0016 |
| 5 | Materia: MAT101 | 0.0014 |
| 6 | nivel_materia | 0.0003 |
| 7 | Carrera: OTRO | 0.0000 |
| 8 | ppa | 0.0000 |
| 9 | Carrera: INF | 0.0000 |
| 10 | Materia: ADM200 | 0.0000 |


### Importancia Agrupada por Variable Original
| Rango | Atributo Original | Importancia Relativa Acumulada |
| :---: | :--- | :---: |
| 1 | repite_materia_binaria | 0.9149 |
| 2 | ppac | 0.0751 |
| 3 | codigo_materia | 0.0097 |
| 4 | nivel_materia | 0.0003 |
| 5 | carrera_alumno | 0.0000 |
| 6 | ppa | 0.0000 |


> [!NOTE]
> Al agrupar las variables originales (sumando las categorías codificadas por One-Hot de `codigo_materia` y `carrera_alumno`), se confirma que **`repite_materia_binaria`** domina con el **91.49%** del peso total, seguida por **`ppac`** (7.51%) y el conjunto de materias específicas (`codigo_materia`, 0.97%). La variable `ppa` presenta una importancia de 0.00% en este modelo, lo que indica que el árbol no utilizó divisiones sobre ella dado que `ppac` ya cubre la información de avance acumulado.

---

## 7. Detalle de Diagnóstico por Modelo (Base)

### Logistic Regression (Modelo Base)

**Reporte de Clasificación (Prueba):**
```text
              precision    recall  f1-score   support

  Sin Riesgo       0.93      0.79      0.86       814
      Riesgo       0.87      0.96      0.92      1213

    accuracy                           0.89      2027
   macro avg       0.90      0.88      0.89      2027
weighted avg       0.90      0.89      0.89      2027

```
**Métricas de Ajuste y Estabilidad:**
- Accuracy (Train vs Test): 0.8898 vs 0.8939
- Recall (Train vs Test): 0.9601 vs 0.9621
- F1-Score (Train vs Test): 0.9147 vs 0.9157
- ROC-AUC (Train vs Test): 0.9394 vs 0.9395
- CV Recall Mean (GroupKFold): 0.9575 (Desviación Estándar: ±0.0054)
**Matriz de Confusión (Prueba):**
- Verdaderos Negativos (Sin Riesgo correctos - TN): 645
- Falsos Positivos (Sin Riesgo erróneos - FP): 169
- Falsos Negativos (Riesgo omitido - FN): 46  ← registros en riesgo no detectados
- Verdaderos Positivos (Riesgo correctos - TP): 1167

---

### Decision Tree (Modelo Base)

**Reporte de Clasificación (Prueba):**
```text
              precision    recall  f1-score   support

  Sin Riesgo       0.99      0.75      0.86       814
      Riesgo       0.86      1.00      0.92      1213

    accuracy                           0.90      2027
   macro avg       0.92      0.87      0.89      2027
weighted avg       0.91      0.90      0.89      2027

```
**Métricas de Ajuste y Estabilidad:**
- Accuracy (Train vs Test): 0.8962 vs 0.8979
- Recall (Train vs Test): 0.9950 vs 0.9951
- F1-Score (Train vs Test): 0.9219 vs 0.9210
- ROC-AUC (Train vs Test): 0.9266 vs 0.9262
- CV Recall Mean (GroupKFold): 0.9983 (Desviación Estándar: ±0.0021)
**Matriz de Confusión (Prueba):**
- Verdaderos Negativos (Sin Riesgo correctos - TN): 613
- Falsos Positivos (Sin Riesgo erróneos - FP): 201
- Falsos Negativos (Riesgo omitido - FN): 6  ← mínimo observado entre todos los modelos evaluados
- Verdaderos Positivos (Riesgo correctos - TP): 1207

---

### Random Forest (Modelo Base)

**Reporte de Clasificación (Prueba):**
```text
              precision    recall  f1-score   support

  Sin Riesgo       0.93      0.79      0.86       814
      Riesgo       0.87      0.96      0.92      1213

    accuracy                           0.89      2027
   macro avg       0.90      0.88      0.89      2027
weighted avg       0.90      0.89      0.89      2027

```
**Métricas de Ajuste y Estabilidad:**
- Accuracy (Train vs Test): 0.8935 vs 0.8944
- Recall (Train vs Test): 0.9678 vs 0.9629
- F1-Score (Train vs Test): 0.9180 vs 0.9161
- ROC-AUC (Train vs Test): 0.9386 vs 0.9350
- CV Recall Mean (GroupKFold): 0.9740 (Desviación Estándar: ±0.0039)
**Matriz de Confusión (Prueba):**
- Verdaderos Negativos (Sin Riesgo correctos - TN): 645
- Falsos Positivos (Sin Riesgo erróneos - FP): 169
- Falsos Negativos (Riesgo omitido - FN): 45  ← registros en riesgo no detectados
- Verdaderos Positivos (Riesgo correctos - TP): 1168

---



---

## Conclusiones Técnicas y Advertencias Metodológicas

> [!WARNING]
> **Advertencia sobre Nota Final igual a 0**:
> Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa.

> [!WARNING]
> **Aclaración sobre Aislamiento de la Encuesta**:
> La encuesta actual se utiliza como diagnóstico complementario sobre hábitos, motivación, asistencia y dependencia de IA. No se utiliza como validación directa del modelo entrenado con datos históricos 2017, debido a que ambos datasets pertenecen a contextos temporales y metodológicos distintos.

1. **Sin Causalidad**: El modelo identifica patrones empíricos y asociaciones estadísticas en los promedios del estudiante, no relaciones de causa-efecto directas.
2. **Uso de Promedios**: Las variables `ppa` y `ppac` representan información acumulada disponible al momento de la inscripción escolar. Si fuesen calculadas posterior a la nota final del periodo bajo análisis, habría riesgo de fuga de información. Su cálculo debe ser estrictamente histórico.
3. **Herramienta de Soporte no Punitiva**: El sistema debe utilizarse exclusivamente como una herramienta de apoyo académico orientada a tutorías docentes y no como mecanismo punitivo de sanción o exclusión.
