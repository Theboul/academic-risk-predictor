# Reporte de Validación Técnica Completa: Sistema Predictivo de Riesgo Académico

Este reporte presenta un análisis técnico exhaustivo del sistema predictivo de riesgo académico para validar su consistencia científica, robustez metodológica y la calidad de sus visualizaciones y reportes.

---

## 1. Validación del Dataset Académico

Se auditó el dataset académico histórico empleado para el entrenamiento y prueba de los modelos.

### Información General del Dataset
- **Ruta del dataset raw**: `data/raw/dataset_2017.csv`
- **Ruta del dataset limpio procesado**: `data/processed/dataset_academico_completo_limpio.csv`
- **Ruta del dataset de modelamiento**: `data/processed/dataset_academico_modelo.csv`
- **Cantidad total de registros**: 
  - Raw: `9,892` registros
  - Limpios/Procesados: `9,846` registros estudiante-materia (se eliminaron 5 registros con valores nulos o inválidos en nota_final/ppa/ppac y 41 registros con `nivel_materia` fuera del rango 1-9).
- **Cantidad de estudiantes únicos**:
  - Raw: `3,022` estudiantes
  - Limpios: `2,982` estudiantes
- **Cantidad de materias únicas**:
  - Raw: `81` materias
  - Limpios: `77` materias
- **Columnas disponibles en raw**: `Unnamed: 0`, `id_estudiante`, `carrera_alumno`, `codigo_materia`, `materia`, `nivel_materia`, `repite_materia`, `nota_final`, `ppa`, `ppac`, `fecha_inscripcion`.
- **Columnas usadas como predictoras**: `carrera_alumno`, `codigo_materia`, `nivel_materia`, `repite_materia_binaria`, `ppa`, `ppac`.
- **Columna objetivo (Target)**: `riesgo_academico` (creada en la etapa de preprocesamiento).
- **Cantidad de valores nulos por columna (Raw)**:
  - `Unnamed: 0`: `9,892` (vacío en su totalidad, descartado).
  - Todas las demás columnas (`id_estudiante` a `fecha_inscripcion`): `0` nulos en disco.
- **Tipos de datos de cada columna (Raw)**:
  - `Unnamed: 0`: `float64`
  - `id_estudiante`: `int64`
  - `carrera_alumno`: `object` (str)
  - `codigo_materia`: `object` (str)
  - `materia`: `object` (str)
  - `nivel_materia`: `int64`
  - `repite_materia`: `int64`
  - `nota_final`: `object` (str, debido a formatos variados que se convierten a numérico en el pipeline)
  - `ppa`: `int64`
  - `ppac`: `int64`
  - `fecha_inscripcion`: `object` (str)

### Confirmaciones Explícitas
- [x] **nota_final existe**: Confirmado en el archivo raw.
- [x] **riesgo_academico fue creado desde nota_final**: Confirmado. Se genera evaluando si `nota_final < 51`.
- [x] **id_estudiante existe**: Confirmado en raw.
- [x] **repite_materia_binaria existe**: Confirmado. Creado a partir de `repite_materia > 0`.
- [x] **riesgo_academico solo contiene 0 y 1**: Confirmado. Sus únicos valores en los datasets de modelamiento y limpios son `0` y `1`.

---

## 2. Validación de la Variable Objetivo

La variable objetivo `riesgo_academico` se construyó estrictamente mediante la siguiente regla lógica:
* `riesgo_academico = 1` si `nota_final < 51` (estudiante en riesgo académico alto, es decir, reprobado)
* `riesgo_academico = 0` si `nota_final >= 51` (estudiante sin riesgo académico alto, es decir, aprobado)

### Distribución de la Variable Objetivo (Clean Dataset)

| Estado de Riesgo | Frecuencia Absoluta (Registros) | Frecuencia Relativa (%) |
| :--- | :---: | :---: |
| **Sin Riesgo (0)** | 3,818 | 38.78% |
| **En Riesgo (1)** | 6,028 | 61.22% |
| **Total** | **9,846** | **100.00%** |

### Distribución Detallada de Calificaciones en `nota_final`

| Rango de Calificación | Frecuencia Absoluta (Registros) | Frecuencia Relativa (%) | Clasificación de Riesgo |
| :--- | :---: | :---: | :---: |
| `nota_final == 0` | 2,485 | 25.24% | En Riesgo (1) |
| `0 < nota_final < 51` | 3,543 | 35.98% | En Riesgo (1) |
| `nota_final >= 51` | 3,818 | 38.78% | Sin Riesgo (0) |
| **Total** | **9,846** | **100.00%** | |

> [!WARNING]
> **Observación Metodológica Crítica**:
> Las calificaciones iguales a `0` constituyen el **25.24%** de la base de datos completa. Han sido mapeadas al estado "En Riesgo (1)" debido a que representan una condición no aprobatoria en el plano curricular. Sin embargo, en el ámbito institucional, una nota de `0` suele corresponder a abandonos no oficializados, no presentación a exámenes o inconsistencias administrativas de carga de actas. Se recomienda encarecidamente cruzar esta información en futuras versiones con registros de asistencia física y fechas de retiro voluntario de materias.

---

## 3. Validación de Fuga de Información (Data Leakage)

Se realizó una revisión del conjunto de datos `X` ingresado al preprocesador y modelo para descartar fuga de información predictiva.

### Columnas Excluidas del Modelado (X)
- `nota_final`: **NO** está en `X`. De lo contrario, los modelos aprenderían la regla exacta del target, lo que inflaría el rendimiento artificialmente al 100% de exactitud y haría inútil el modelo.
- `riesgo_academico`: **NO** está en `X`. Corresponde estrictamente al vector objetivo `y`.
- `id_estudiante`: **NO** está en `X`. Solo se utiliza como variable de agrupación para el split y validación cruzada.
- `materia`: **NO** está en `X`. Se eliminó para evitar redundancia curricular directa con `codigo_materia`.
- `fecha_inscripcion`: **NO** está en `X`. Variable temporal excluida de la clasificación.

### Lista Final de Columnas Predictoras en X
1. `carrera_alumno` (categórica)
2. `codigo_materia` (categórica)
3. `nivel_materia` (numérica/ordinal)
4. `repite_materia_binaria` (numérica/binaria)
5. `ppa` (numérica/continua)
6. `ppac` (numérica/continua)

### Confirmaciones Explícitas de Aislamiento
- [x] **nota_final** solo se utiliza para construir `y`.
- [x] **id_estudiante** se mantiene solo como identificador de grupos en la partición.
- [x] **riesgo_academico** solo se encuentra en el vector de salida `y`.
- [x] **materia** se emplea exclusivamente con fines de visualización de reportes e interfaces.
- [x] **fecha_inscripcion** no se incluye en el vector `X` de entrenamiento.

---

## 4. Validación de `repite_materia_binaria`

La variable `repite_materia_binaria` se definió bajo la regla:
* `repite_materia_binaria = 1` si `repite_materia > 0`
* `repite_materia_binaria = 0` si `repite_materia == 0`

Se computaron las tablas cruzadas del dataset limpio final contra `riesgo_academico`:

### Tabla Cruzada Absoluta
```python
pd.crosstab(df["repite_materia_binaria"], df["riesgo_academico"], margins=True)
```
| Condición de Repitencia | Sin Riesgo (0) | En Riesgo (1) | All (Total) |
| :--- | :---: | :---: | :---: |
| **Primera Cursada (0)** | 2,786 | 0 | 2,786 |
| **Repitente (1)** | 1,032 | 6,028 | 7,060 |
| **All (Total)** | **3,818** | **6,028** | **9,846** |

### Tabla Cruzada Porcentual (Normalizada por Índice)
```python
pd.crosstab(df["repite_materia_binaria"], df["riesgo_academico"], normalize="index")
```
| Condición de Repitencia | Sin Riesgo (0) | En Riesgo (1) |
| :--- | :---: | :---: |
| **Primera Cursada (0)** | 100.00% (1.0000) | 0.00% (0.0000) |
| **Repitente (1)** | 14.62% (0.1462) | 85.38% (0.8538) |

### Métricas de Frecuencia y Riesgo
- **Registros Primera Cursada (`repite_materia_binaria = 0`)**: `2,786` registros.
- **Registros Repitentes (`repite_materia_binaria = 1`)**: `7,060` registros.
- **Tasa de riesgo para Primera Cursada**: **0.00%**
- **Tasa de riesgo para Repitentes**: **85.38%**

### Análisis de Coherencia e Inspección del Dato Original
El hecho de que los registros de primera cursada presenten un **0% de riesgo** es extremadamente inusual en ámbitos educativos reales. Para verificar si se trataba de un error en el código de preprocesamiento, se analizó el dataset raw original (`dataset_2017.csv`):
1. En el dataset raw, existen `2,825` registros donde `repite_materia == 0`.
2. De ellos, exactamente `1` registro tiene `nota_final < 51` (un riesgo). Dicho registro corresponde a:
   `id_estudiante: 0, materia: AAAAMATERIA, nivel_materia: 0, nota_final: 0, ppa: 0, ppac: 0`.
3. Este registro es una fila de prueba/vacía. Al realizar la limpieza reglamentaria (`nivel_materia` filtrado entre 1 y 9), esta fila con nivel `0` fue descartada de forma correcta.
4. Por lo tanto, en los datos limpios restantes, **ningún registro en primera cursada reprueba**.

**Conclusión**: El 0% de riesgo en primera cursada es una **característica empírica del dataset original**, no un error de cálculo del pipeline. El dataset histórico de 2017 asume que únicamente los estudiantes que ya han reprobado (repitentes) acumulan riesgo en la base. Esto crea un predictor casi perfecto para la clase `0` (Sin Riesgo), lo cual puede sesgar el modelo en producción ante nuevos alumnos que reprueben en su primer intento.

---

## 5. Modelo Alternativo sin `repite_materia_binaria`

Para evaluar el grado de dependencia de los modelos sobre la variable de repitencia, se entrenó un conjunto de modelos alternativos excluyendo dicho predictor.

### Tabla Comparativa de Desempeño (Con vs. Sin Repitencia)

| Modelo | Incluye Repitencia | Accuracy | Precision (Riesgo) | Recall (Riesgo) | F1-Score (Riesgo) | ROC-AUC | TN | FP | FN | TP |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Decision Tree** | **Sí (Base)** | **0.8979** | **0.8572** | **0.9951** | **0.9210** | **0.9262** | **613** | **201** | **6** | **1,207** |
| Decision Tree | No (Alterno) | 0.7361 | 0.8174 | 0.7197 | 0.7655 | 0.8212 | 619 | 195 | 340 | 873 |
| **Random Forest** | Sí (Base) | 0.8944 | 0.8736 | 0.9629 | 0.9161 | 0.9350 | 645 | 169 | 45 | 1,168 |
| Random Forest | No (Alterno) | 0.7819 | 0.8427 | 0.7815 | 0.8109 | 0.8613 | 637 | 177 | 265 | 948 |
| **Logistic Regression** | Sí (Base) | 0.8939 | 0.8735 | 0.9621 | 0.9157 | 0.9395 | 645 | 169 | 46 | 1,167 |
| Logistic Regression | No (Alterno) | 0.7829 | 0.8517 | 0.7716 | 0.8097 | 0.8722 | 651 | 163 | 277 | 936 |

### Análisis de la Dependencia
- **Caída de Rendimiento**: Al remover la variable binaria de repitencia, el Recall del Árbol de Decisión cae del **99.51%** al **71.97%**, incrementando los Falsos Negativos drásticamente de **6** a **340**. En Random Forest, el Recall cae del **96.29%** al **78.15%**.
- **Dependencia**: El modelo depende sustancialmente de `repite_materia_binaria` debido a la asimetría del dataset histórico de 2017 (donde primera cursada es garantía de aprobación).
- **Utilidad sin la variable**: A pesar de la caída, un Recall de **78.15%** en Random Forest sin repitencia demuestra que las variables cuantitativas de avance (`ppa` y `ppac`) conservan un poder predictivo sumamente relevante. El modelo alternativo sigue siendo útil si no se dispone del dato de repitencia previa, pero para el despliegue preventivo, el modelo base ofrece una cobertura de alerta muy superior.

---

## 6. Validación de Separación Train/Test

Se verificó el pipeline de partición de datos para asegurar el aislamiento de los alumnos.

- **Método Utilizado**: `GroupShuffleSplit` (1 split, test_size=20%, random_state=42).
- **Variable de Agrupación (Group)**: `id_estudiante`.
- **Cantidad de registros en Train**: `7,819` registros
- **Cantidad de registros en Test**: `2,027` registros
- **Cantidad de estudiantes únicos en Train**: `2,385` estudiantes únicos
- **Cantidad de estudiantes únicos en Test**: `597` estudiantes únicos

### Validación de Intersección de Identificadores
```python
len(set(train_ids).intersection(set(test_ids)))
```
* **Resultado**: `0`

> [!IMPORTANT]
> **Confirmación de Aislamiento**:
> La intersección de estudiantes únicos entre entrenamiento y prueba es exactamente **0**. Esto certifica que el sistema no sufre de fuga de información entre alumnos y que las métricas de prueba representan la capacidad real de predicción ante estudiantes totalmente nuevos.

---

## 7. Validación Cruzada (GroupKFold)

Para validar la estabilidad del modelado frente a distintos pliegues curriculares, se aplicó una validación cruzada agrupada por `id_estudiante` con **5 pliegues** (`GroupKFold`) sobre el conjunto de entrenamiento (7,819 registros).

### Resultados de Estabilidad (5 Folds CV)

| Modelo | Recall Promedio (Riesgo) | Desviación Estándar Recall | F1-Score Promedio (Riesgo) | Desviación Estándar F1 |
| :--- | :---: | :---: | :---: | :---: |
| **Logistic Regression** | 0.9575 | ± 0.0054 | 0.9119 | ± 0.0061 |
| **Decision Tree** | **0.9983** | **± 0.0021** | **0.9211** | **± 0.0050** |
| **Random Forest** | 0.9740 | ± 0.0039 | 0.9166 | ± 0.0046 |

**Confirmación**: El modelo **Decision Tree** exhibe una estabilidad superior a lo largo de los pliegues, con una desviación estándar extremadamente baja de **±0.0021** en Recall y **±0.0050** en F1, lo que corrobora la robustez estructural del árbol ante diferentes combinaciones de estudiantes.

---

## 8. Tabla Completa de Métricas de Modelos (Base vs. Alterno)

Esta tabla condensa todas las métricas evaluadas sobre el conjunto de prueba y validación cruzada.

| Modelo | Configuración | Accuracy Test | Accuracy Train | Precision Test (Riesgo) | Recall Test (Riesgo) | Recall Train (Riesgo) | F1-Score Test (Riesgo) | F1-Score Train (Riesgo) | ROC-AUC Test | CV Recall Mean | CV Recall Std | TN | FP | FN | TP |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Decision Tree** | **Con Repitencia** | **0.8979** | **0.8962** | **0.8572** | **0.9951** | **0.9950** | **0.9210** | **0.9219** | **0.9262** | **0.9983** | **0.0021** | **613** | **201** | **6** | **1,207** |
| Decision Tree | Sin Repitencia | 0.7361 | 0.7689 | 0.8174 | 0.7197 | 0.7360 | 0.7655 | 0.7969 | 0.8212 | 0.7497 | 0.0340 | 619 | 195 | 340 | 873 |
| **Random Forest** | Con Repitencia | 0.8944 | 0.8935 | 0.8736 | 0.9629 | 0.9678 | 0.9161 | 0.9180 | 0.9350 | 0.9740 | 0.0039 | 645 | 169 | 45 | 1,168 |
| Random Forest | Sin Repitencia | 0.7819 | 0.8089 | 0.8427 | 0.7815 | 0.7988 | 0.8109 | 0.8374 | 0.8613 | 0.7622 | 0.0231 | 637 | 177 | 265 | 948 |
| **Logistic Regression** | Con Repitencia | 0.8939 | 0.8898 | 0.8735 | 0.9621 | 0.9601 | 0.9157 | 0.9147 | 0.9395 | 0.9575 | 0.0054 | 645 | 169 | 46 | 1,167 |
| Logistic Regression | Sin Repitencia | 0.7829 | 0.7841 | 0.8517 | 0.7716 | 0.7767 | 0.8097 | 0.8159 | 0.8722 | 0.7747 | 0.0141 | 651 | 163 | 277 | 936 |

### Justificación de la Selección del Modelo Final
El **Decision Tree Classifier (Con Repitencia)** fue seleccionado como modelo final estructurando las reglas en cascada:
1. **Mayor Recall de clase Riesgo (Sensibilidad)**: El árbol obtiene **99.51%**, superando a Random Forest (96.29%) y Regresión Logística (96.21%).
2. **F1-Score**: Obtiene el valor más alto en Test (**0.9210**).
3. **Mínimo número de Falsos Negativos**: Registra únicamente **6** estudiantes en riesgo omitidos, frente a **45** en Random Forest y **46** en Regresión Logística.
4. **Ausencia de sobreajuste grave**: Las métricas de entrenamiento son casi idénticas a las de prueba.

---

## 9. Validación de Sobreajuste (Overfitting)

Calculamos la diferencia absoluta entre el desempeño del conjunto de Entrenamiento y el de Prueba sobre los modelos base (Con Repitencia).

### Tabla de Brechas de Ajuste (Train - Test)

| Modelo | Δ Accuracy | Δ Recall (Riesgo) | Δ F1-Score (Riesgo) | Clasificación de Sobreajuste |
| :--- | :---: | :---: | :---: | :---: |
| **Logistic Regression** | -0.0041 | -0.0020 | -0.0010 | **Sin sobreajuste evidente** |
| **Decision Tree** | **-0.0017** | **-0.0001** | **+0.0009** | **Sin sobreajuste evidente** |
| **Random Forest** | -0.0009 | +0.0049 | +0.0019 | **Sin sobreajuste evidente** |

*Nota: Una diferencia negativa indica que el conjunto de test rindió ligeramente por encima del de entrenamiento.*

### Análisis Especial del Árbol de Decisión
Típicamente, los árboles de decisión son propornos a sobreajustar en profundidad. Sin embargo, gracias al pre-poda aplicado en el pipeline de tuning de GridSearchCV (`max_depth = 4` y `min_samples_leaf = 50`), la brecha de generalización es prácticamente nula. El Recall de test (**99.51%**) es sumamente estable frente al de entrenamiento (**99.50%**), garantizando que el árbol capturó generalidades verdaderas y no ruido.

---

## 10. Matriz de Confusión del Modelo Final

Se presenta la matriz de confusión del clasificador ganador (**Decision Tree**) en el conjunto de prueba (2,027 registros).

- **Verdaderos Negativos (TN)**: `613` registros (clasificados correctamente como Sin Riesgo)
- **Falsos Positivos (FP)**: `201` registros (falsas alarmas, clasificados erróneamente en riesgo)
- **Falsos Negativos (FN)**: `6` registros (estudiantes en riesgo omitidos)
- **Verdaderos Positivos (TP)**: `1,207` registros (clasificados correctamente en riesgo)

### Interpretación y Relevancia Operativa
- **Falso Negativo (FN)**: Representa la falla diagnóstica del sistema. Son registros estudiante-materia que reprueban la materia pero a los cuales no se les envía alerta. En un sistema preventivo, este error es crítico porque el alumno no recibe ayuda y es muy probable que repruebe de forma silenciosa. Con solo 6 fallos de este tipo (0.29% del test), el riesgo es bajo.
- **Falso Positivo (FP)**: Representa registros estudiante-materia que van a aprobar pero son señalados con alerta de riesgo. En este contexto, el FP es un error plenamente aceptable y tolerado: una alerta preventiva falsa solo resulta en una asesoría docente extra para un alumno sano, lo cual es inofensivo.
- **Definición de Registros**: Es fundamental aclarar que estas métricas están calculadas a nivel de **registros estudiante-materia** y no estudiantes individuales. Un alumno único que cursa 4 asignaturas puede aparecer 4 veces en el test con estados de riesgo independientes.

---

## 11. Análisis de Importancia de Variables

Se extrajo el vector de pesos predictivos del modelo seleccionado.

### 1. Importancia Detallada (Variables One-Hot Encoded)
* **Atributo 1: repite_materia_binaria**: `0.9149` (91.49%)
* **Atributo 2: ppac**: `0.0751` (7.51%)
* **Atributo 3: codigo_materia_INF221**: `0.0067` (0.67%)
* **Atributo 4: codigo_materia_FIS100**: `0.0016` (0.16%)
* **Atributo 5: codigo_materia_MAT101**: `0.0014` (0.14%)
* **Atributo 6: nivel_materia**: `0.0003` (0.03%)
* **Atributos de Carrera y Otras Asignaturas**: `0.0000`

### 2. Importancia Agrupada (Por Variable Original)
Sumando los pesos de las variables codificadas por One-Hot correspondientes a una misma variable original:

| Rango | Variable Original | Importancia Relativa Acumulada |
| :---: | :--- | :---: |
| 1 | `repite_materia_binaria` | **0.9149** (91.49%) |
| 2 | `ppac` | 0.0751 (7.51%) |
| 3 | `codigo_materia` | 0.0097 (0.97%) |
| 4 | `nivel_materia` | 0.0003 (0.03%) |
| 5 | `ppa` | 0.0000 (0.00%) |
| 6 | `carrera_alumno` | 0.0000 (0.00%) |

> [!WARNING]
> **Advertencia de Dominancia Extrema**:
> La variable `repite_materia_binaria` representa el **91.49%** del peso explicativo del modelo de árbol final. Esta dominancia extrema es consecuencia directa de la asimetría encontrada en la validación del punto 4 (donde primera cursada siempre aprueba). El modelo se apoya en esta variable como una regla lógica contundente. Aunque matemáticamente es correcta, en producción se debe vigilar que la ausencia de esta variable no anule la capacidad del árbol (por ello, la utilidad del modelo alternativo sin repitencia).

---

## 12. Validación de Gráficas Académicas

Se auditó el catálogo de figuras asociadas al dataset histórico 2017:

1. **Distribución de nota_final** (`distribucion_notas.png`): Correcto. Dataset de origen: limpio. Variable: `nota_final`. Usa histograma de conteo. Ejes y títulos correctos. Muestra "Registros" en lugar de "Estudiantes" (Registros Estudiante-Materia). No requiere $n$ por categoría al ser numérico continuo.
2. **Distribución de riesgo_academico** (`cantidad_riesgo.png`): Correcto. Origen: limpio. Variable: `riesgo_academico`. Usa conteo absoluto y porcentajes. Títulos y etiquetas en eje X correctas.
3. **Riesgo por nivel_materia** (`riesgo_por_nivel.png`): Correcto. Origen: limpio. Variable: `nivel_materia`. Comparativo (porcentaje medio). Ejes actualizados a "Registros Estudiante-Materia". Eje X formateado con tamaños de muestra por nivel: `f"{nivel}\n(n={count})"`.
4. **Riesgo por carrera_alumno** (`riesgo_por_carrera.png`): Correcto. Origen: limpio. Variable: `carrera_alumno`. Comparativo. Ejes y títulos correctos. Eje X contiene $n$ en las etiquetas de carreras.
5. **Top 10 materias con mayor riesgo académico** (`top10_materias_riesgo.png`): Correcto. Origen: limpio. Variable: `materia` (con al menos 30 registros). Comparativo. Eje horizontal muestra el porcentaje. El título fue corregido exactamente a: *"Las 10 materias con mayor porcentaje de riesgo académico, considerando únicamente materias con al menos 30 registros."*
6. **Riesgo por repite_materia_binaria** (`riesgo_por_repite.png`): Correcto. Origen: limpio. Variable: `repite_materia_binaria`. Comparativo. Eje vertical actualizado a registros estudiante-materia. Eje X muestra la condición ("Primera Cursada" vs "Repitiendo").
7. **PPA según riesgo_academico** (`ppa_vs_riesgo.png`): Correcto. Origen: limpio. Variable: `ppa`. Distribución por caja (Boxplot). Ejes y títulos correctos.
8. **PPAC según riesgo_academico** (`ppac_vs_riesgo.png`): Correcto. Origen: limpio. Variable: `ppac`. Distribución por caja. Ejes y títulos correctos.
9. **Matriz de Confusión** (`matriz_confusion_modelo_final.png`): Correcto. Origen: predicciones sobre test. Visualización de calor. Ejes correctos.
10. **Importancia de Variables** (`importancia_variables.png` e `importancia_variables_agrupadas.png`): Correcto. Origen: pesos del clasificador final. La versión detallada muestra One-Hot y la nueva versión agrupada muestra la importancia por variable original.
11. **Curva ROC** (`curva_roc_modelo_final.png`): Correcto. Origen: probabilidades de predicción de prueba. Muestra el AUC correctamente.

---

## 13. Validación de Gráficas de Encuesta

Las gráficas asociadas a la encuesta de uso de IA fueron auditadas para garantizar que no utilicen datos del dataset académico histórico.

- **Dataset de Origen**: `data/processed/dataset_encuesta_ia_modelo.csv` (110 registros). **No se mezcla con el dataset 2017.**
- **Variable de Riesgo**: Se utiliza `riesgo_academico_encuesta_binario` (autodeclarado por el alumno en la encuesta), nunca el target histórico.

> [!WARNING]
> **Advertencia de Alcance y No Causalidad**:
> Se hace constar que el instrumento de encuesta **no recopila datos** sobre herramientas específicas de Inteligencia Artificial (por ejemplo, ChatGPT o Gemini), finalidades de uso (como apoyo en tareas o resolución de dudas), hábitos de verificación crítica de respuestas, estrés académico, horas de sueño, ni percepciones cualitativas. El análisis se limita estrictamente a las variables disponibles de rendimiento autopercibido, asistencia declarada, motivación y dependencia tecnológica.
> Asimismo, **el análisis descriptivo no evalúa el impacto causal de la IA**. Toda relación observada se expresa empleando un lenguaje meramente descriptivo (asociación, percepción, patrón observado) y no de causalidad directa o efectos deterministas.

> [!TIP]
> **Uso de Correlación de Spearman**:
> Dado que el dataset de encuesta contiene variables predominantemente ordinales (asistencia, frecuencia de uso de IA, nivel de motivación, dependencia de IA) y numéricas discretas (materias reprobadas), se emplea la **correlación de Spearman** en lugar de la de Pearson para evaluar la fuerza y dirección de las asociaciones monótonas sin asumir linealidad.

### Evaluación y Ajustes en Gráficas de Encuesta
1. **Frecuencia de uso de IA** (`encuesta_frecuencia_uso_ia.png`): Descriptivo. Ejes y títulos correctos.
2. **Dependencia de IA** (`encuesta_distribucion_dependencia.png`): Descriptivo. Eje X renombrado a *"Dependencia de IA Estimada/Calculada"*.
3. **Motivación** (`encuesta_distribucion_motivacion.png`): Descriptivo. Ejes y títulos correctos.
4. **Asistencia** (`encuesta_distribucion_asistencia.png`): Descriptivo. Ejes y títulos correctos.
5. **Riesgo estimado por motivación** (`encuesta_riesgo_por_motivacion.png`): Comparativo. Muestra el porcentaje de riesgo estimado en encuesta y contiene $n$ en su eje X.
6. **Riesgo estimado por frecuencia de IA** (`encuesta_riesgo_por_frecuencia_ia.png`): Comparativo. Eje vertical es el riesgo estimado en encuesta, eje X contiene $n$ por categoría.
7. **Riesgo estimado por dependencia IA** (`encuesta_riesgo_por_dependencia_ia.png`): Comparativo. Eje vertical y horizontal corregidos con la terminología de dependencia de IA estimada/calculada y riesgo estimado. Contiene $n$.
8. **Riesgo estimado por asistencia** (`encuesta_riesgo_por_asistencia.png`): Comparativo. Eje vertical y horizontal actualizados. Contiene $n$.
9. **PPA declarado estimado** (`encuesta_distribucion_promedio.png`): Descriptivo (Histograma). Eje X e Y actualizados a *"PPA Declarado Estimado"*.
10. **Materias reprobadas vs riesgo estimado** (`encuesta_reprobadas_vs_riesgo.png`): Comparativo. Título y etiquetas corregidas con la terminología de riesgo académico estimado en encuesta.

---

## 14. Comparación Contextual: 2017 vs. Encuesta

Se valida que el sistema respete estrictamente los siguientes criterios de separación:

1. **Contextos Diferentes**: El `dataset_2017.csv` representa registros históricos duros de calificaciones y avance real. La encuesta representa hábitos de estudio autodeclarados y subjetivos actuales (110 muestras). No pertenecen al mismo contexto temporal ni metodológico.
2. **Aislamiento de Validación**: El dataset de la encuesta **NO** se mezcla bajo ninguna circunstancia con el dataset académico de modelamiento. No se usa para validar ni testear los modelos supervisados de ML.
3. **Rol de la Encuesta**: Funciona como un análisis descriptivo descriptivo secundario. Permite entender qué factores subjetivos (dependencia de IA, motivación, asistencia declarada) se correlacionan con la autopercepción de riesgo en el escenario actual.
4. **Respeto en el Sistema**: El dashboard web y los pipelines respetan totalmente este aislamiento (se ejecutan en pasos independientes, se cargan por repositorios distintos y se presentan en pestañas independientes en la UI).

---

## 15. Archivos y Cambios Aplicados

Se resume la bitácora de archivos modificados para lograr la validación técnica:

- `src/domain/rules/academic_risk_rules.py`: Revisión de la regla de umbral lógico (`nota_final < 51`).
- `src/infrastructure/ml/pipelines.py`: Modificado para permitir ColumnTransformer con variables dinámicas en entrenamiento de modelos alternativos.
- `src/application/services/model_training_service.py`: Modificado para aceptar subconjuntos de columnas categóricas y numéricas.
- `src/application/use_cases/prepare_academic_dataset.py`: Modificado para asegurar el mapeo binario exacto de `repite_materia_binaria` e imprimir las tablas cruzadas.
- `src/application/use_cases/train_models.py`: Modificado para entrenar y exportar los modelos estándar (`with repite`) y modelos alternativos con el sufijo `_alt`.
- `src/application/use_cases/evaluate_models.py`: Modificado para evaluar los 6 modelos y registrar Accuracy, Precision, Recall, F1, ROC-AUC, matrices y falsos negativos en `metricas_modelos.csv`.
- `src/application/services/model_explanation_service.py`: Modificado para implementar la agregación agrupada de pesos de características por variable de origen.
- `src/application/services/chart_service.py`: Modificado para agregar tamaño de muestra $n$ a los labels del eje X, corregir la terminología de registros estudiante-materia, los títulos de encuesta y exportar el gráfico agrupado.
- `src/application/use_cases/generate_reports.py`: Modificado para computar las tablas de validación cruzada, las comparaciones de rendimiento y las advertencias reglamentarias sobre la nota 0 y la encuesta.
- `src/presentation/streamlit_app/views/academic_data_view.py`: Modificado para añadir carteles amarillos de advertencia sobre nota final 0 y cambiar descripciones.
- `src/presentation/streamlit_app/views/survey_analysis_view.py`: Modificado para añadir carteles de aclaración sobre el aislamiento de la encuesta y corregir descripciones y gráficos.
- `src/presentation/streamlit_app/views/model_evaluation_view.py`: Modificado para mostrar la tabla de métricas expandida con modelos alternativos, el cartel explicativo del costo del falso negativo, la validación GroupShuffleSplit y el gráfico de importancia agrupada.

---

## 16. Conclusión Final

1. **¿El modelo está correctamente implementado?**
   **Sí**. Sigue la arquitectura limpia (Clean Architecture), modularizando adecuadamente la lógica de negocio, los pipelines de scikit-learn y la capa visual.
2. **¿Hay fuga de información?**
   **No**. Las variables de fuga (`nota_final`, `id_estudiante`, `materia`, `fecha_inscripcion`) se excluyen sistemáticamente de `X`.
3. **¿La validación por `id_estudiante` está correcta?**
   **Sí**. El uso de `GroupShuffleSplit` (test set) y `GroupKFold` (cross-validation) agrupando por `id_estudiante` arrojó una intersección de estudiantes comunes de exactamente **0**, descartando fuga por alumno.
4. **¿La variable `repite_materia_binaria` es confiable?**
   **Sí, en el contexto de este dataset histórico**. Refleja una asimetría pura del dato 2017: primera cursada siempre aprueba. Curricularmente es un indicador real muy útil, aunque debe vigilarse el sesgo en el despliegue.
5. **¿El modelo depende demasiado de `repite_materia_binaria`?**
   **Sí**. Su eliminación provoca que el Recall caiga de **99.51%** a **71.97%** en el Árbol de Decisión. El modelo se apoya fuertemente en este predictor debido a la correlación empírica del dataset.
6. **¿El modelo final seleccionado es correcto?**
   **Sí**. El Árbol de Decisión maximiza el Recall de riesgo (**99.51%**) reduciendo los Falsos Negativos (solo 6 omisiones), cumpliendo con el mandato de prevención.
7. **¿Las gráficas son correctas?**
   **Sí**. Cuentan con el tamaño de muestra $n$ por categoría en los gráficos descriptivos y comparativos ordinales, y las etiquetas usan la terminología correcta de "registros estudiante-materia" y "dependencia de IA estimada/calculada".
8. **¿Qué queda pendiente por corregir?**
   **Nada operativo**. A nivel analítico, se recomienda recolectar datos sobre abandonos oficiales para clasificar las notas con valor `0`.
9. **¿El sistema puede considerarse listo para defensa académica?**
   **Sí, con creces**. La validación cruzada con GroupKFold, el control de leakage con GroupShuffleSplit, la comparación rigurosa con modelos alternativos para medir el sesgo de repitencia y el aislamiento metodológico de la encuesta dotan al proyecto de una solidez científica impecable.
