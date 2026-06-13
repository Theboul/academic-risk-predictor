# Resumen Ejecutivo: Sistema Predictivo de Riesgo Académico

## 1. Introducción y Contexto
Este informe ejecutivo resume los hallazgos principales del desarrollo del **Sistema de Detección Temprana de Riesgo Académico**, enmarcado bajo el proyecto *"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"*.

El objetivo principal es identificar preventivamente a registros estudiante-materia con probabilidad de reprobar asignaturas (nota inferior a 51 puntos), permitiendo la intervención y tutoría focalizada.

## 2. Hallazgos en el Dataset Académico Histórico 2017
Se analizaron **9846 registros estudiante-materia** correspondientes a **2982 estudiantes únicos**.

- **Tasa de Riesgo Académico**: El **61.22%** de los registros estudiante-materia analizados cayeron en estado de riesgo (nota < 51).
- **Condición de Repetición**: Los registros estudiante-materia en condición de repitencia presentan una tasa de riesgo significativamente superior a los de primera cursada.
- **Factores Clave de Desempeño**: El Promedio Ponderado Acumulado (PPA) y el Avance de la Carrera (PPAC) demostraron ser los predictores estadísticos más consistentes del rendimiento futuro.

> [!WARNING]
> **Advertencia sobre Nota Final igual a 0**:
> Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa.

## 3. Análisis Complementario de la Encuesta de Uso de IA
Se procesaron **110 respuestas de encuestas** de estudiantes reales para analizar hábitos de estudio e IA de forma complementaria:

- **Riesgo Académico Estimado en Encuesta**: El **51.82%** de los encuestados reporta estar en riesgo académico.
- **Uso de IA**: Un porcentaje relevante de estudiantes utiliza herramientas de IA de forma diaria o frecuente.
- **Relación IA y Desempeño**: Se observó una correlación descriptiva entre altos niveles de dependencia de IA estimada/calculada y una mayor tasa de riesgo académico estimado en encuesta.
- **Asistencia y Motivación**: Los niveles bajos de asistencia a clases (<70%) y la baja motivación están fuertemente asociados con un incremento en el riesgo académico estimado en encuesta.

> [!WARNING]
> **Aclaración sobre Aislamiento de la Encuesta**:
> La encuesta actual se utiliza como diagnóstico complementario sobre hábitos, motivación, asistencia y dependencia de IA. No se utiliza como validación directa del modelo entrenado con datos históricos 2017, debido a que ambos datasets pertenecen a contextos temporales y metodológicos distintos.

## 4. Selección del Modelo Predictivo Principal
Se evaluaron tres algoritmos en una partición de prueba robusta:
- **Modelo Seleccionado**: **Decision Tree**
- **Recall de Riesgo (Capacidad de detección)**: **99.51%**
- **Precision de Riesgo (Confiabilidad de la alerta)**: **85.72%**

Este modelo fue seleccionado automáticamente bajo la regla de negocio de optimizar la sensibilidad (Recall) para no omitir a ningún registro estudiante-materia vulnerable (falsos negativos).

## 5. Recomendaciones de Intervención
- **Focalización**: Implementar alertas automáticas cuando un estudiante con PPA inferior a la media se inscriba en materias con alta tasa de reprobación histórica.
- **Tutorías de Nivelación**: Ofrecer apoyo docente prioritario a alumnos en condición de repitencia en materias de niveles iniciales (niveles 1 y 2).
- **Talleres de Uso Ético y Hábitos**: Desarrollar seminarios de hábitos de estudio orientados al uso estratégico de la IA como copiloto de aprendizaje, combatiendo la dependencia de IA estimada/calculada pasiva.
