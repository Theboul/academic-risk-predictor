# Resumen Ejecutivo: Sistema Predictivo de Riesgo Académico

## 1. Introducción y Contexto
Este informe ejecutivo resume los hallazgos principales del desarrollo del **Sistema de Detección Temprana de Riesgo Académico**, enmarcado bajo el proyecto *"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"*.

El objetivo principal es identificar preventivamente registros estudiante-materia con probabilidad de reprobar asignaturas (nota inferior a 51 puntos), permitiendo la intervención y tutoría focalizada antes de que se concrete la reprobación.

## 2. Hallazgos en el Dataset Académico Histórico 2017
Se analizaron **9846 registros estudiante-materia** correspondientes a **2982 estudiantes únicos**.

- **Tasa de Riesgo Académico**: El **61.22%** de los registros estudiante-materia analizados se encuentran en estado de riesgo (nota < 51).
- **Condición de Repetición**: Los registros en condición de repitencia presentan una tasa de riesgo del **85.38%**, frente al **0%** observado en registros de primera cursada en este dataset. Esta asimetría es la principal característica estructural del dataset histórico 2017.
- **Variables de Avance Académico**: El Promedio Ponderado Acumulado (PPA) y el Avance de la Carrera (PPAC) muestran una asociación estadística notable con el riesgo académico y son los predictores con mayor aporte predictivo después de la variable de repitencia.

> [!WARNING]
> **Advertencia sobre Nota Final igual a 0**:
> Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa, ya que constituyen el 25.24% de la base de datos.

> [!WARNING]
> **Advertencia sobre Dominancia de `repite_materia_binaria`**:
> El análisis de importancia de variables revela que `repite_materia_binaria` concentra el **91.49%** del peso predictivo del modelo seleccionado. Esto es consecuencia directa de la asimetría empírica del dataset: en los datos históricos de 2017, ningún registro de primera cursada presenta reprobación. Esta dominancia extrema debe tenerse en cuenta al interpretar las predicciones, especialmente en contextos con estudiantes que reprueben por primera vez.

## 3. Análisis Complementario de la Encuesta de Uso de IA
Se procesaron **110 respuestas de encuesta** de estudiantes actuales para analizar hábitos de estudio y uso de IA de forma **exclusivamente descriptiva y complementaria**:

- **Riesgo Académico Estimado en Encuesta**: El **51.82%** de los estudiantes encuestados fueron clasificados con riesgo académico estimado en encuesta, según la escala autodeclarada del instrumento.
- **Uso de IA**: Un porcentaje relevante de estudiantes declara utilizar herramientas de IA de forma diaria o frecuente.
- **Relación IA y Desempeño**: Se observó una asociación descriptiva entre altos niveles de dependencia de IA estimada/calculada y una mayor tasa de riesgo académico estimado en encuesta. **Esta relación es de carácter descriptivo y no implica causalidad directa.**
- **Asistencia y Motivación**: Los niveles bajos de asistencia (<70%) y la baja motivación están asociados descriptivamente con un incremento en el riesgo académico estimado en encuesta.

> [!WARNING]
> **Aclaración sobre Aislamiento y Alcance de la Encuesta**:
> La encuesta se utiliza como diagnóstico complementario sobre hábitos, motivación, asistencia y dependencia de IA. No valida directamente el modelo entrenado con datos históricos 2017, ya que ambos datasets pertenecen a contextos temporales y metodológicos distintos.
> Asimismo, el instrumento **no recopila datos** sobre herramientas específicas de IA (p. ej., ChatGPT, Gemini), finalidades de uso, hábitos de verificación crítica, estrés académico, horas de sueño ni percepciones cualitativas del rendimiento. El análisis se limita a las variables disponibles en el dataset de encuesta.

## 4. Selección del Modelo Predictivo Principal
Se evaluaron tres algoritmos (Regresión Logística, Árbol de Decisión y Random Forest) en configuración base (con repitencia) y alternativa (sin repitencia), utilizando partición `GroupShuffleSplit` por `id_estudiante`:

- **Modelo Seleccionado**: **Decision Tree** (configuración base con repitencia)
- **Recall de Riesgo (Capacidad de detección)**: **99.51%**
- **Precision de Riesgo (Confiabilidad de la alerta)**: **85.72%**
- **Falsos Negativos en el conjunto de prueba**: **6** registros

Este modelo fue seleccionado bajo la regla de negocio de optimizar el Recall para **minimizar la omisión de registros estudiante-materia vulnerables** (falsos negativos), ya que el costo educativo de no alertar a un alumno en riesgo supera al de generar una alerta preventiva innecesaria.

## 5. Módulo de Estimación Individual de Riesgo Académico
El sistema incluye un módulo de **simulación individual** que permite ingresar datos de un registro estudiante-materia y obtener una estimación orientativa de riesgo.

> [!NOTE]
> **Carácter del Módulo**:
> Este módulo funciona como un **estimador o simulador individual de carácter orientativo**, basado en los modelos entrenados con datos históricos. **No constituye un sistema institucional en tiempo real** ni se encuentra conectado a bases de datos académicas activas. Sus resultados deben interpretarse como referencia complementaria y no como diagnóstico definitivo.

El módulo permite alternar entre:
- **Modelo Base Histórico** (con `repite_materia_binaria`): alta sensibilidad al historial de repetición.
- **Modelo Alternativo** (sin `repite_materia_binaria`): basado exclusivamente en PPA, PPAC y nivel de materia, recomendado para estudiantes en primera cursada.

Los niveles de alerta (Bajo, Medio, Alto) corresponden a rangos derivados de la probabilidad continua estimada por el clasificador binario y no representan clases originales del dataset.

## 6. Recomendaciones de Intervención
- **Focalización**: Implementar alertas tempranas para estudiantes con PPA inferior a la media que se inscriban en materias con alta tasa histórica de reprobación.
- **Tutorías de Nivelación**: Priorizar apoyo docente a alumnos en condición de repitencia en materias de niveles iniciales (niveles 1 y 2).
- **Hábitos y Uso Reflexivo de IA**: Promover seminarios orientados al uso estratégico de herramientas de IA como apoyo al aprendizaje, con énfasis en evitar la dependencia pasiva y fomentar la verificación crítica de información.
- **Mejora del Dataset**: Recolectar datos sobre causas de retiro y abandono para reclasificar correctamente los registros con nota final igual a 0 en versiones futuras del modelo.
