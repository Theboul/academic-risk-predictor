# 📊 Catálogo de Gráficos — Sistema Predictivo de Riesgo Académico

Este documento describe cada gráfico generado por el sistema, su tipo, el método estadístico o probabilístico utilizado para construirlo, y qué información aporta al análisis.

Los gráficos se dividen en dos grupos:
- **Gráficos Académicos**: basados en el dataset histórico 2017 (`dataset_2017.csv`).
- **Gráficos de Encuesta**: basados en la encuesta actual de hábitos de uso de IA (`dataset_encuesta_ia_modelo.csv`).

> [!NOTE]
> Ambos conjuntos de gráficos se generan de forma **completamente independiente** y nunca mezclan datos entre sí.

---

## 🎓 Gráficos Académicos (Dataset Histórico 2017)

### 1. `distribucion_notas.png` — Histograma con KDE de la Nota Final

| Atributo | Detalle |
|---|---|
| **Tipo** | Histograma + Curva de Densidad |
| **Variable** | `nota_final` (numérica continua) |
| **Método Estadístico** | Histograma de frecuencias con estimación de densidad por kernel (KDE - Kernel Density Estimation) |

**¿Qué calcula?**

El histograma divide la escala de notas (0–100) en 20 intervalos (bins) y cuenta cuántos registros caen en cada uno. La **curva KDE** superpuesta estima la función de densidad de probabilidad de la distribución real de las notas usando un kernel Gaussiano:

$$\hat{f}(x) = \frac{1}{nh} \sum_{i=1}^{n} K\!\left(\frac{x - x_i}{h}\right)$$

Donde $K$ es el kernel Gaussiano (distribución normal), $h$ es el ancho de banda (bandwidth) calculado automáticamente por la regla de Silverman, $n$ es el número de registros y $x_i$ son las notas individuales.

**¿Qué muestra?**
- La forma de la distribución de calificaciones finales.
- La línea vertical roja marca el **umbral de aprobación = 51** (punto de corte para clasificar el riesgo académico).
- Permite detectar si la distribución es bimodal, sesgada o uniforme.

---

### 2. `cantidad_riesgo.png` — Gráfico de Barras de Conteo por Estado de Riesgo

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras (countplot) |
| **Variable** | `riesgo_academico` (binaria: 0 / 1) |
| **Método Estadístico** | Conteo de frecuencias absolutas y relativas (frecuencia relativa = n_clase / n_total) |

**¿Qué calcula?**

Cuenta la frecuencia absoluta de cada clase (Sin Riesgo = 0, En Riesgo = 1) y calcula el **porcentaje** sobre el total de registros:

$$\text{Proporción de Riesgo} = \frac{\text{Registros con Riesgo}}{\text{Total de Registros}} \times 100$$

**¿Qué muestra?**
- El desbalance de clases en el dataset (61.22% En Riesgo vs 38.78% Sin Riesgo).
- Este desbalance justifica metodológicamente priorizar el **Recall** sobre la Exactitud (Accuracy) como métrica principal del modelo predictivo.

---

### 3. `riesgo_por_nivel.png` — Tasa de Riesgo por Nivel de Materia

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras agrupado |
| **Variables** | `nivel_materia` (ordinal 1–9) vs `riesgo_academico` |
| **Método Estadístico** | Media aritmética de la variable binaria de riesgo por grupo (equivalente a la proporción / tasa de riesgo del grupo) |

**¿Qué calcula?**

Para cada nivel de materia $g$, calcula la tasa de riesgo:

$$\bar{r}_g = \frac{\sum_{i \in g} \text{riesgo}_i}{n_g} \times 100$$

Como `riesgo_academico` es binaria (0 o 1), su media es equivalente a la proporción de registros en riesgo dentro de ese grupo.

**¿Qué muestra?**
- Cómo varía el porcentaje de riesgo según el semestre de la materia.
- Permite identificar si los niveles iniciales o finales tienen mayor concentración de reprobación.
- Cada barra incluye el tamaño de muestra $n$ de ese nivel.

---

### 4. `riesgo_por_carrera.png` — Tasa de Riesgo por Carrera del Alumno

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras horizontal |
| **Variables** | `carrera_alumno` (categórica) vs `riesgo_academico` |
| **Método Estadístico** | Media aritmética por grupo (tasa de riesgo por carrera) |

**¿Qué calcula?**

Misma lógica que el gráfico anterior, pero agrupado por carrera:

$$\bar{r}_{\text{carrera}} = \frac{\sum_{i \in \text{carrera}} \text{riesgo}_i}{n_{\text{carrera}}} \times 100$$

**¿Qué muestra?**
- Qué carreras concentran mayor porcentaje de registros en riesgo académico.
- Ordena las carreras de mayor a menor riesgo para facilitar la comparación.

---

### 5. `top10_materias_riesgo.png` — Top 10 Materias con Mayor Tasa de Riesgo

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras horizontal (ranking) |
| **Variables** | `materia` vs `riesgo_academico` |
| **Método Estadístico** | Media aritmética por grupo, con **filtro mínimo de tamaño muestral** (n ≥ 30) |
| **Filtro aplicado** | Solo se consideran materias con al menos 30 registros |

**¿Qué calcula?**

Calcula la tasa de riesgo por materia (igual que los anteriores) y aplica un corte de significancia por tamaño muestral mínimo:

$$\bar{r}_{\text{materia}} = \frac{\sum_{i \in \text{materia}} \text{riesgo}_i}{n_{\text{materia}}} \times 100 \quad \text{si } n_{\text{materia}} \geq 30$$

**¿Qué muestra?**
- Las 10 asignaturas con mayor concentración de reprobación histórica entre las estadísticamente representativas.
- El umbral de n ≥ 30 evita que materias con muy pocos registros distorsionen el ranking.

---

### 6. `riesgo_por_repite.png` — Tasa de Riesgo por Condición de Repitencia

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras comparativo |
| **Variables** | `repite_materia_binaria` (0/1) vs `riesgo_academico` |
| **Método Estadístico** | Media aritmética por grupo (tasa de riesgo por condición) |

**¿Qué calcula?**

$$\bar{r}_{0} = 0.00\% \quad \text{(Primera Cursada)} \qquad \bar{r}_{1} = 85.38\% \quad \text{(Repitente)}$$

**¿Qué muestra?**
- La asimetría estructural del dataset: ningún registro de primera cursada reprueba, mientras que el 85.38% de los repitentes sí lo hace.
- Esta visualización es fundamental para comprender por qué `repite_materia_binaria` domina el modelo con 91.49% de importancia.

---

### 7. `ppa_vs_riesgo.png` — Distribución del PPA según Estado de Riesgo

| Atributo | Detalle |
|---|---|
| **Tipo** | Boxplot (diagrama de caja y bigotes) |
| **Variables** | `ppa` (numérica continua) vs `riesgo_academico` (binaria) |
| **Método Estadístico** | Estadísticos de posición y dispersión: mediana, cuartiles Q1 y Q3, rango intercuartílico (IQR) y valores atípicos |

**¿Qué calcula?**

Para cada grupo (Sin Riesgo / En Riesgo), el boxplot calcula:

| Estadístico | Fórmula |
|---|---|
| Mediana (Q2) | Valor central que divide al 50% de los datos |
| Cuartil 1 (Q1) | Valor que supera al 25% de los datos |
| Cuartil 3 (Q3) | Valor que supera al 75% de los datos |
| IQR | $Q3 - Q1$ |
| Bigotes | $[Q1 - 1.5 \cdot IQR,\; Q3 + 1.5 \cdot IQR]$ |
| Outliers | Valores fuera del rango de los bigotes |

**¿Qué muestra?**
- Si los estudiantes con PPA más alto están menos expuestos al riesgo académico (asociación negativa).
- Permite comparar la dispersión del promedio acumulado entre estudiantes en riesgo y sin riesgo.

---

### 8. `ppac_vs_riesgo.png` — Distribución del PPAC según Estado de Riesgo

| Atributo | Detalle |
|---|---|
| **Tipo** | Boxplot |
| **Variables** | `ppac` (numérica continua) vs `riesgo_academico` (binaria) |
| **Método Estadístico** | Estadísticos de posición y dispersión (idénticos al gráfico anterior) |

**¿Qué muestra?**
- La relación entre el avance académico acumulado (PPAC) y el riesgo de reprobación.
- En el modelo ganador, `ppac` es la segunda variable más importante (7.51%), lo que se puede visualizar aquí: los estudiantes con riesgo tienen PPAC consistentemente más bajo.

---

### 9. `matriz_confusion_modelo_final.png` — Matriz de Confusión

| Atributo | Detalle |
|---|---|
| **Tipo** | Heatmap de calor anotado (2×2) |
| **Variables** | Clase Real vs Clase Predicha |
| **Método Estadístico** | Conteo directo de las 4 combinaciones posibles de clasificación binaria |

**¿Qué calcula?**

| | Predicho: Sin Riesgo (0) | Predicho: En Riesgo (1) |
|---|---|---|
| **Real: Sin Riesgo (0)** | TN = 613 | FP = 201 |
| **Real: En Riesgo (1)** | FN = 6 | TP = 1207 |

A partir de estos valores se derivan todas las métricas del modelo:

$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
$$\text{Recall (Sensibilidad)} = \frac{TP}{TP + FN}$$
$$\text{Precision} = \frac{TP}{TP + FP}$$
$$\text{F1} = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

**¿Qué muestra?**
- El número de estudiantes en riesgo que el modelo detectó correctamente (TP = 1207).
- Los falsos negativos (FN = 6): registros en riesgo que el modelo no detectó — el error más costoso en un sistema preventivo.
- Los falsos positivos (FP = 201): alertas preventivas innecesarias — aceptables en este contexto.

---

### 10. `curva_roc_modelo_final.png` — Curva ROC

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de línea (curva ROC) |
| **Variables** | Tasa de Falsos Positivos (FPR) vs Tasa de Verdaderos Positivos (TPR) |
| **Método Estadístico** | Curva ROC (Receiver Operating Characteristic) y métrica AUC (Área Bajo la Curva) |

**¿Qué calcula?**

Para distintos umbrales de probabilidad $\theta \in [0, 1]$, calcula:

$$\text{TPR}(\theta) = \frac{TP(\theta)}{TP(\theta) + FN(\theta)} \qquad \text{FPR}(\theta) = \frac{FP(\theta)}{FP(\theta) + TN(\theta)}$$

El **AUC** es el área bajo esta curva, calculado mediante integración numérica (regla del trapecio):

$$\text{AUC} = \int_0^1 \text{TPR}(\text{FPR}) \, d(\text{FPR})$$

Un AUC = 1.0 es un clasificador perfecto; AUC = 0.50 equivale a azar aleatorio. El modelo obtiene **AUC = 0.9262**.

**¿Qué muestra?**
- La capacidad discriminativa del modelo en todos los umbrales de decisión posibles.
- Cuanto más se acerca la curva a la esquina superior izquierda, mejor discrimina el modelo.

---

### 11. `importancia_variables.png` — Importancia de Variables (One-Hot)

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras horizontal (ranking) |
| **Variables** | Todas las variables codificadas por One-Hot |
| **Método Estadístico** | Feature Importance del Árbol de Decisión (impureza de Gini reducida) |

**¿Qué calcula?**

El Árbol de Decisión calcula la importancia de cada variable como la reducción total de la **impureza de Gini** que produce esa variable en todas las divisiones (splits) del árbol, ponderada por el número de muestras que pasan por cada nodo:

$$I(v) = \sum_{\text{nodos con }v} \frac{n_t}{n} \cdot \left[ G(t) - \frac{n_{t_L}}{n_t} G(t_L) - \frac{n_{t_R}}{n_t} G(t_R) \right]$$

Donde $G(t) = 1 - \sum_k p_{tk}^2$ es el índice de Gini del nodo $t$, y $p_{tk}$ es la proporción de la clase $k$ en ese nodo.

**¿Qué muestra?**
- `repite_materia_binaria` absorbe el **91.49%** de la importancia total.
- Las variables codificadas por One-Hot (e.g., `codigo_materia_INF221`) aparecen individualmente con importancias muy bajas.

---

### 12. `importancia_variables_agrupadas.png` — Importancia Agrupada por Variable Original

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras horizontal |
| **Variables** | Variables originales de negocio |
| **Método Estadístico** | Suma de importancias Gini de todas las columnas One-Hot que pertenecen a la misma variable original |

**¿Qué calcula?**

$$I_{\text{agrupada}}(\text{var}) = \sum_{\text{cols One-Hot de var}} I(\text{col})$$

**¿Qué muestra?**
- Una vista consolidada que facilita interpretar el aporte de cada variable de negocio real (`repite_materia_binaria`, `ppac`, `codigo_materia`, etc.) sin fragmentación por codificación.

---

## 🤖 Gráficos de Encuesta (Hábitos de Uso de IA)

> [!WARNING]
> Todos los gráficos de encuesta utilizan exclusivamente el dataset de encuesta (`dataset_encuesta_ia_modelo.csv`, 110 registros). La variable de riesgo usada aquí es `riesgo_academico_encuesta_binario` (autodeclarada), **nunca** el target histórico. Los patrones observados son **descriptivos y no implican causalidad**.

---

### 13. `encuesta_frecuencia_uso_ia.png` — Distribución de Frecuencia de Uso de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras de conteo |
| **Variable** | `frecuencia_uso_ia_desc` (ordinal: Nunca → Diariamente) |
| **Método Estadístico** | Conteo de frecuencias absolutas por categoría |

**¿Qué muestra?**
- Cuántos estudiantes encuestados declaran usar IA con cada nivel de frecuencia.

---

### 14. `encuesta_distribucion_dependencia.png` — Distribución de Dependencia de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras de conteo |
| **Variable** | `dependencia_ia_desc` (ordinal: Ninguna → Alta) |
| **Método Estadístico** | Conteo de frecuencias absolutas por categoría |

**¿Qué muestra?**
- La distribución del grado de dependencia tecnológica autodeclarada de los encuestados.

---

### 15. `encuesta_distribucion_motivacion.png` — Distribución de Motivación

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras de conteo |
| **Variable** | `motivacion_desc` (ordinal: Muy Baja → Muy Alta) |
| **Método Estadístico** | Conteo de frecuencias absolutas por categoría |

---

### 16. `encuesta_perfil_uso_ia.png` — Distribución de Perfiles de Uso de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras de conteo anotado |
| **Variable** | `perfil_uso_ia` (categórica construida) |
| **Método Estadístico** | Conteo de frecuencias absolutas. Los perfiles se construyen mediante una **regla de clasificación determinista** basada en dos variables ordinales |

**¿Cómo se construye el perfil?**

La variable `perfil_uso_ia` se genera con la siguiente regla lógica determinista (no probabilística):

```
si frecuencia_uso_ia ≤ 1  → "Uso Bajo"
si frecuencia_uso_ia == 2:
    si dependencia_ia ≤ 1  → "Uso Moderado Autónomo"
    si dependencia_ia > 1   → "Uso Moderado Dependiente"
si frecuencia_uso_ia ≥ 3:
    si dependencia_ia ≤ 1  → "Uso Alto Autónomo"
    si dependencia_ia > 1   → "Uso Alto Dependiente"
```

La distinción entre **Autónomo** y **Dependiente** permite separar estudiantes con frecuencia de uso media-alta que mantienen criterio propio de aquellos que muestran dependencia tecnológica, evitando ocultar casos de riesgo en el uso moderado.

---

### 17. `encuesta_riesgo_por_dependencia_ia.png` — Tasa de Riesgo Estimado por Dependencia de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras con porcentajes |
| **Variables** | `dependencia_ia_desc` vs `riesgo_academico_encuesta_binario` |
| **Método Estadístico** | Media aritmética de la variable binaria de riesgo por grupo (tasa de riesgo por nivel de dependencia) |

$$\bar{r}_{\text{dependencia}} = \frac{\sum_{i \in \text{grupo}} \text{riesgo\_encuesta}_i}{n_{\text{grupo}}} \times 100$$

**¿Qué muestra?**
- Si existe una asociación descriptiva entre mayor dependencia de IA y mayor proporción de riesgo autodeclarado.
- Cada barra incluye el tamaño de muestra $n$ del grupo.

---

### 18. `encuesta_riesgo_por_asistencia.png` — Tasa de Riesgo Estimado por Nivel de Asistencia

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras con porcentajes |
| **Variables** | `asistencia_desc` vs `riesgo_academico_encuesta_binario` |
| **Método Estadístico** | Media aritmética por grupo (tasa de riesgo por rango de asistencia) |

---

### 19. `encuesta_riesgo_por_motivacion.png` — Tasa de Riesgo Estimado por Nivel de Motivación

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras con porcentajes |
| **Variables** | `motivacion_desc` vs `riesgo_academico_encuesta_binario` |
| **Método Estadístico** | Media aritmética por grupo |

---

### 20. `encuesta_riesgo_por_frecuencia_ia.png` — Tasa de Riesgo Estimado por Frecuencia de Uso de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras con porcentajes |
| **Variables** | `frecuencia_uso_ia_desc` vs `riesgo_academico_encuesta_binario` |
| **Método Estadístico** | Media aritmética por grupo |

---

### 21. `encuesta_ia_vs_horas_estudio.png` — Horas de Estudio según Frecuencia de Uso de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Boxplot por grupos |
| **Variables** | `frecuencia_uso_ia_desc` (ordinal) vs `horas_estudio_semana` (numérica) |
| **Método Estadístico** | Estadísticos de posición y dispersión por grupo: mediana, Q1, Q3, IQR, bigotes y outliers (idéntico al boxplot de PPA) |

**¿Qué muestra?**
- Si existe una asociación descriptiva entre la frecuencia de uso de IA y el tiempo semanal dedicado al estudio.
- Permite detectar si los grupos con uso más intensivo de IA reportan menos horas de estudio autónomo.

---

### 22. `encuesta_ia_vs_dependencia.png` — Nivel de Dependencia según Frecuencia de Uso de IA

| Atributo | Detalle |
|---|---|
| **Tipo** | Gráfico de barras apiladas (stacked barplot) al 100% |
| **Variables** | `frecuencia_uso_ia_desc` vs `dependencia_ia_desc` |
| **Método Estadístico** | Tabla de contingencia normalizada por filas (frecuencia relativa condicional) |

**¿Qué calcula?**

Calcula la **tabla de contingencia** entre las dos variables ordinales y la normaliza por fila para obtener la distribución condicional de la dependencia dado el nivel de frecuencia:

$$P(\text{dependencia} = d \mid \text{frecuencia} = f) = \frac{n_{fd}}{\sum_d n_{fd}} \times 100$$

Esto equivale a calcular `pd.crosstab(frecuencia, dependencia, normalize='index')`.

**¿Qué muestra?**
- Qué proporción de estudiantes con cada nivel de frecuencia cae en cada categoría de dependencia.
- Permite identificar si el uso diario de IA se correlaciona con mayor dependencia tecnológica.

---

### 23. `encuesta_distribucion_promedio.png` — Distribución del PPA Declarado

| Atributo | Detalle |
|---|---|
| **Tipo** | Histograma con KDE |
| **Variable** | `promedio_actual` (numérica continua — promedio autopercibido) |
| **Método Estadístico** | Histograma de frecuencias + estimación KDE con kernel Gaussiano (igual que el histograma de notas) |

**¿Qué muestra?**
- Cómo se distribuye el promedio académico autopercibido por los encuestados.

---

### 24. `encuesta_reprobadas_vs_riesgo.png` — Materias Reprobadas según Riesgo Estimado en Encuesta

| Atributo | Detalle |
|---|---|
| **Tipo** | Boxplot |
| **Variables** | `riesgo_academico_encuesta_binario` vs `materias_reprobadas_num` (numérica) |
| **Método Estadístico** | Estadísticos de posición y dispersión por grupo (mediana, Q1, Q3, IQR, bigotes) |

**¿Qué muestra?**
- Si los estudiantes que se autoperciben en riesgo tienen históricamente más materias reprobadas acumuladas.

---

### 25. `encuesta_matriz_correlacion.png` — Matriz de Correlación de Spearman

| Atributo | Detalle |
|---|---|
| **Tipo** | Heatmap de correlaciones |
| **Variables** | `frecuencia_uso_ia`, `dependencia_ia`, `asistencia`, `motivacion`, `horas_estudio_semana`, `promedio_actual`, `materias_reprobadas` |
| **Método Estadístico** | **Correlación de Spearman** (correlación de rangos) |

**¿Por qué Spearman y no Pearson?**

La **correlación de Pearson** asume que las variables son de escala continua y que la relación entre ellas es lineal. En la encuesta, la mayoría de variables son **ordinales** (asistencia, frecuencia, motivación, dependencia) o **numéricas discretas** (materias reprobadas). La correlación de **Spearman** es más apropiada porque:

1. No asume linealidad — mide asociaciones **monótonas**.
2. Es robusta ante **distribuciones no normales**.
3. Trabaja correctamente con **datos ordinales**.

**¿Qué calcula?**

Para cada par de variables $(X, Y)$, convierte los valores a rangos $rg_X$ y $rg_Y$, y luego calcula:

$$\rho_s = 1 - \frac{6 \sum_{i=1}^n d_i^2}{n(n^2 - 1)}$$

Donde $d_i = rg_{X_i} - rg_{Y_i}$ es la diferencia de rangos para cada observación $i$, y $n = 110$ es el número de encuestados.

El coeficiente $\rho_s$ varía entre **-1** (correlación negativa perfecta) y **+1** (correlación positiva perfecta). Un valor de 0 indica ausencia de asociación monótona.

**¿Qué muestra?**
- La fuerza y dirección de las asociaciones entre todas las variables de la encuesta.
- Por ejemplo: si la asistencia y el promedio autopercibido tienen correlación positiva, o si la dependencia de IA y las materias reprobadas están asociadas.

---

## 📋 Resumen Comparativo de Métodos Estadísticos

| Gráfico | Método Principal | Tipo de Variable |
|---|---|---|
| Distribución de notas | Histograma + KDE (Kernel Gaussiano) | Numérica continua |
| Conteo por riesgo | Frecuencia absoluta y relativa | Binaria |
| Riesgo por nivel/carrera/materia/repitencia | Media aritmética de variable binaria (= tasa de riesgo) | Binaria vs categórica/ordinal |
| Top 10 materias | Media aritmética con filtro n ≥ 30 | Binaria vs categórica |
| PPA / PPAC / Horas estudio / Reprobadas vs riesgo | Boxplot: mediana, Q1, Q3, IQR, bigotes | Numérica vs binaria/categórica |
| Curva ROC | TPR y FPR en distintos umbrales, AUC por integración trapezoidal | Probabilidades del clasificador |
| Importancia de variables | Reducción de impureza de Gini por nodo del árbol | Pesos del clasificador |
| Importancia agrupada | Suma de importancias Gini por variable original | Pesos del clasificador |
| Perfil de uso de IA | Regla lógica determinista (frecuencia × dependencia) | Ordinal × ordinal |
| Dependencia vs frecuencia (stacked) | Tabla de contingencia normalizada por filas | Ordinal × ordinal |
| Heatmap de correlaciones | Correlación de Spearman (rangos) | Ordinales y numéricas discretas |
| Distribución de PPA declarado | Histograma + KDE (Kernel Gaussiano) | Numérica continua |
