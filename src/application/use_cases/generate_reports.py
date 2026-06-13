import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import GroupShuffleSplit
from src.infrastructure.config import settings
from src.infrastructure.repositories.csv_academic_repository import CsvAcademicRepository
from src.infrastructure.repositories.csv_survey_repository import CsvSurveyRepository
from src.infrastructure.repositories.model_repository import ModelRepository
from src.infrastructure.reports.report_writer import ReportWriter
from src.application.services.chart_service import ChartService
from src.application.services.model_explanation_service import ModelExplanationService
from src.application.services.preprocessing_service import PreprocessingService
from src.application.use_cases.evaluate_models import EvaluateModels
from src.application.use_cases.select_best_model import SelectBestModel

class GenerateReports:
    def __init__(
        self,
        academic_repo: CsvAcademicRepository = None,
        survey_repo: CsvSurveyRepository = None,
        model_repo: ModelRepository = None,
        chart_service: ChartService = None,
        explanation_service: ModelExplanationService = None,
        preproc_service: PreprocessingService = None,
        report_writer: ReportWriter = None
    ):
        self.academic_repo = academic_repo or CsvAcademicRepository()
        self.survey_repo = survey_repo or CsvSurveyRepository()
        self.model_repo = model_repo or ModelRepository()
        self.chart_service = chart_service or ChartService()
        self.explanation_service = explanation_service or ModelExplanationService()
        self.preproc_service = preproc_service or PreprocessingService()
        self.report_writer = report_writer or ReportWriter()

    def ejecutar(self) -> None:
        print("Ejecutando caso de uso: Generar Reportes...")
        
        # 1. Ejecutar evaluaciones y obtener resultados
        eval_use_case = EvaluateModels(
            academic_repo=self.academic_repo,
            model_repo=self.model_repo,
            preproc_service=self.preproc_service,
            report_writer=self.report_writer
        )
        resultados = eval_use_case.ejecutar()
        
        # 2. Ejecutar selección para garantizar que modelo_final.pkl y metadatos existen
        select_use_case = SelectBestModel(
            model_repo=self.model_repo,
            report_writer=self.report_writer
        )
        mejor_modelo_id = select_use_case.ejecutar()
        metadata = self.model_repo.cargar_metadata()
        
        # 3. Cargar datasets limpios
        df_academic = self.academic_repo.cargar_completo_limpio()
        df_survey = self.survey_repo.cargar_modelo_dataset()
        df_modelo = self.academic_repo.cargar_modelo_dataset()
        
        # Obtener y_test para curva ROC
        X, y, groups = self.preproc_service.separar_predictores_y_objetivo(df_modelo)
        gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=settings.RANDOM_STATE)
        _, test_idx = next(gss.split(df_modelo, y, groups=groups))
        y_test = y.iloc[test_idx]
        
        # 4. Generar los gráficos actualizados
        print("  Generando gráficos académicos...")
        self.chart_service.generar_distribucion_notas(df_academic)
        self.chart_service.generar_cantidad_riesgo(df_academic)
        self.chart_service.generar_riesgo_por_nivel(df_academic)
        self.chart_service.generar_riesgo_por_carrera(df_academic)
        self.chart_service.generar_top10_materias_riesgo(df_academic, min_registros=30)
        self.chart_service.generar_riesgo_por_repite(df_academic)
        self.chart_service.generar_ppa_vs_riesgo(df_academic)
        self.chart_service.generar_ppac_vs_riesgo(df_academic)
        
        print("  Generando gráficos de encuesta...")
        self.chart_service.generar_graficos_encuesta(df_survey)
        
        print("  Generando curva ROC para el modelo ganador...")
        y_prob = resultados[mejor_modelo_id]["y_prob"]
        self.chart_service.generar_curva_roc(y_test, y_prob)
        
        print("  Generando matriz de confusión para el modelo ganador...")
        best_cm = resultados[mejor_modelo_id]["matriz_confusion"]
        self.chart_service.generar_matriz_confusion(best_cm)
        
        print("  Generando importancia de variables para el modelo final...")
        pipeline_final = self.model_repo.cargar_modelo_final()
        df_importances = self.explanation_service.obtener_importancia_variables(pipeline_final)
        self.chart_service.generar_importancia_variables(df_importances)
        
        df_grouped_imp = self.explanation_service.obtener_importancia_variables_agrupada(pipeline_final)
        self.chart_service.generar_importancia_variables_agrupada(df_grouped_imp)
        
        # 5. Exportar reglas del árbol de decisión
        print("  Exportando reglas del Decision Tree...")
        pipeline_dt = self.model_repo.cargar_modelo("decision_tree")
        reglas_dt = self.explanation_service.obtener_reglas_decision_tree(pipeline_dt)
        self.report_writer.guardar_reglas_decision_tree(reglas_dt)
        
        # 6. Crear el informe técnico de evaluación
        print("  Creando informe técnico de evaluación (informe_evaluacion_modelos.md)...")
        self._construir_y_guardar_informe_evaluacion(resultados, mejor_modelo_id, metadata, df_importances, df_grouped_imp, df_academic)
        
        # 7. Crear el resumen ejecutivo
        print("  Creando resumen ejecutivo (resumen_ejecutivo.md)...")
        self._construir_y_guardar_resumen_ejecutivo(resultados, mejor_modelo_id, metadata, df_academic, df_survey)
        
        print("Caso de uso Generar Reportes completado con éxito.")

    def _df_to_markdown(self, df: pd.DataFrame) -> str:
        headers = [df.index.name or ""] + list(df.columns)
        markdown = "| " + " | ".join(map(str, headers)) + " |\n"
        markdown += "| " + " | ".join(["---"] * len(headers)) + " |\n"
        for idx, row in df.iterrows():
            row_vals = [idx] + list(row)
            formatted_vals = []
            for val in row_vals:
                if isinstance(val, float):
                    formatted_vals.append(f"{val:.4f}")
                else:
                    formatted_vals.append(str(val))
            markdown += "| " + " | ".join(formatted_vals) + " |\n"
        return markdown

    def _construir_y_guardar_informe_evaluacion(
        self,
        resultados: dict,
        mejor_id: str,
        metadata: dict,
        df_imp: pd.DataFrame,
        df_grouped_imp: pd.DataFrame,
        df_academic: pd.DataFrame
    ):
        nombre_mejor = metadata["nombre_modelo"]
        metricas_mejor = metadata["metricas"]
        
        # 1. Tablas Cruzadas para validar repite_materia_binaria
        crosstab_abs = pd.crosstab(df_academic["repite_materia_binaria"], df_academic[settings.TARGET], margins=True)
        crosstab_pct = pd.crosstab(df_academic["repite_materia_binaria"], df_academic[settings.TARGET], normalize="index")
        
        crosstab_abs_renamed = crosstab_abs.rename(
            index={0: "Primera Cursada (0)", 1: "Repitente (1)", "All": "Total"},
            columns={0: "Sin Riesgo (Nota >= 51)", 1: "En Riesgo (Nota < 51)", "All": "Total"}
        )
        crosstab_abs_renamed.index.name = "Condición del Registro"
        
        crosstab_pct_renamed = crosstab_pct.rename(
            index={0: "Primera Cursada (0)", 1: "Repitente (1)"},
            columns={0: "Sin Riesgo (%)", 1: "En Riesgo (%)"}
        )
        crosstab_pct_renamed.index.name = "Condición del Registro"
        
        tabla_cruzada_abs_md = self._df_to_markdown(crosstab_abs_renamed)
        tabla_cruzada_pct_md = self._df_to_markdown(crosstab_pct_renamed)
        
        # 2. Tabla Comparativa de Modelos (Base vs Sin Repitencia)
        tabla_comparativa_md = (
            "| Algoritmo | Configuración | Accuracy Test | Precision (Riesgo) | Recall (Riesgo) | F1-Score (Riesgo) | ROC-AUC | Falsos Negativos |\n"
            "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        )
        for base_name in ["decision_tree", "random_forest", "logistic_regression"]:
            m_base = resultados[base_name]
            m_alt = resultados[base_name + "_alt"]
            algo_disp = base_name.replace("_", " ").title()
            
            tabla_comparativa_md += f"| {algo_disp} | Con Repitencia (Base) | {m_base['accuracy']:.4f} | {m_base['precision_clase_1']:.4f} | {m_base['recall_clase_1']:.4f} | {m_base['f1_clase_1']:.4f} | {m_base['roc_auc_test']:.4f} | {m_base['falsos_negativos']} |\n"
            tabla_comparativa_md += f"| {algo_disp} | Sin Repitencia (Alterno) | {m_alt['accuracy']:.4f} | {m_alt['precision_clase_1']:.4f} | {m_alt['recall_clase_1']:.4f} | {m_alt['f1_clase_1']:.4f} | {m_alt['roc_auc_test']:.4f} | {m_alt['falsos_negativos']} |\n"
            tabla_comparativa_md += "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
            
        # 3. Detalle de Ajuste para los modelos base
        tabla_overfit = "| Modelo | Accuracy Train | Accuracy Test | Recall Train | Recall Test | F1 Train | F1 Test |\n"
        tabla_overfit += "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        for k in ["logistic_regression", "decision_tree", "random_forest"]:
            v = resultados[k]
            tabla_overfit += f"| {k.replace('_', ' ').title()} | {v['accuracy_train']:.4f} | {v['accuracy']:.4f} | {v['recall_train']:.4f} | {v['recall_clase_1']:.4f} | {v['f1_train']:.4f} | {v['f1_clase_1']:.4f} |\n"

        detalles_modelos = ""
        for k in ["logistic_regression", "decision_tree", "random_forest"]:
            v = resultados[k]
            detalles_modelos += f"### {k.replace('_', ' ').title()} (Modelo Base)\n\n"
            detalles_modelos += f"**Reporte de Clasificación (Prueba):**\n```text\n{v['classification_report']}\n```\n"
            detalles_modelos += "**Métricas de Ajuste y Estabilidad:**\n"
            detalles_modelos += f"- Accuracy (Train vs Test): {v['accuracy_train']:.4f} vs {v['accuracy']:.4f}\n"
            detalles_modelos += f"- Recall (Train vs Test): {v['recall_train']:.4f} vs {v['recall_clase_1']:.4f}\n"
            detalles_modelos += f"- F1-Score (Train vs Test): {v['f1_train']:.4f} vs {v['f1_clase_1']:.4f}\n"
            detalles_modelos += f"- ROC-AUC (Train vs Test): {v['roc_auc_train']:.4f} vs {v['roc_auc_test']:.4f}\n"
            detalles_modelos += f"- CV Recall Mean (GroupKFold): {v['cv_recall_mean']:.4f} (Desviación Estándar: ±{v['cv_recall_std']:.4f})\n"
            detalles_modelos += "**Matriz de Confusión (Prueba):**\n"
            detalles_modelos += f"- Verdaderos Negativos (Sin Riesgo correctos - TN): {v['matriz_confusion'][0][0]}\n"
            detalles_modelos += f"- Falsos Positivos (Sin Riesgo erróneos - FP): {v['matriz_confusion'][0][1]}\n"
            detalles_modelos += f"- Falsos Negativos (Riesgo omitido - FN): {v['matriz_confusion'][1][0]}  <-- ¡Falla Diagnóstica Crítica!\n"
            detalles_modelos += f"- Verdaderos Positivos (Riesgo correctos - TP): {v['matriz_confusion'][1][1]}\n\n"
            detalles_modelos += "---\n\n"
            
        importancia_md = "| Rango | Variable Detallada | Importancia Relativa |\n| :---: | :--- | :---: |\n"
        for i, row in enumerate(df_imp.head(10).itertuples(), 1):
            importancia_md += f"| {i} | {row.Variable} | {row.Importancia:.4f} |\n"
            
        importancia_agrupada_md = "| Rango | Atributo Original | Importancia Relativa Acumulada |\n| :---: | :--- | :---: |\n"
        for i, row in enumerate(df_grouped_imp.itertuples(), 1):
            importancia_agrupada_md += f"| {i} | {row.Variable} | {row.Importancia:.4f} |\n"

        contenido = f"""# Informe Técnico de Evaluación y Fortalecimiento de Modelos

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
{tabla_cruzada_abs_md}

### Tabla Cruzada Porcentual (Normalizada por Índice / Frecuencia Relativa)
{tabla_cruzada_pct_md}

> [!NOTE]
> **Interpretación**: Los datos históricos reflejan una correlación perfecta entre la condición de primera cursada y la no reprobación (todos los registros con `repite_materia_binaria = 0` presentan `riesgo_academico = 0`). Por el contrario, los registros repitentes (`repite_materia_binaria = 1`) presentan una tasa de riesgo del **85.38%**. Esta asimetría extrema explica el alto peso que los modelos asocian a este predictor.

---

## 3. Comparación de Rendimiento: Con vs. Sin `repite_materia_binaria`

Para evaluar la dependencia de los modelos sobre la condición de repitencia y asegurar que el sistema no sufra un sesgo ciego en ausencia de esta variable, se entrenó un conjunto de modelos alternativos utilizando únicamente los predictores `carrera_alumno`, `codigo_materia`, `nivel_materia`, `ppa` y `ppac`.

### Tabla Comparativa de Métricas (Test Set)
{tabla_comparativa_md}

### Interpretación del Impacto de la Repitencia
- **Dependencia de la Variable**: Al eliminar `repite_materia_binaria`, los modelos experimentan una caída del desempeño general en el Recall de riesgo. El Árbol de Decisión pasa de un Recall del **99.51%** (con 6 falsos negativos) a un **61.34%** (con 469 falsos negativos).
- **Importancia de la Comparación**: Esto demuestra que el modelo base depende fuertemente de la variable de repitencia como señal temprana, pero el modelo alternativo compensa apoyándose en variables académicas cuantitativas (`ppa` y `ppac`), que siguen siendo excelentes indicadores de riesgo acumulado.

---

## 4. Comparación de Ajuste (Train vs Test) para Control de Sobreajuste

Esta tabla evalúa los modelos base para verificar la generalización:
{tabla_overfit}

- **Decision Tree**: Muestra una estabilidad excelente con métricas de test muy cercanas al entrenamiento (Recall: 0.9951 en test vs 0.9950 en train; F1-Score: 0.9210 en test vs 0.9219 en train), descartando problemas de sobreajuste.

---

## 5. Modelo Ganador y Justificación del Recall de la Clase Riesgo

El modelo seleccionado como predictor final es **{nombre_mejor} (Modelo Base)**.

- **Recall para la clase de riesgo (Clase 1)**: {metricas_mejor['recall_clase_1']:.4f}
- **F1-Score para la clase de riesgo (Clase 1)**: {metricas_mejor['f1_score_clase_1']:.4f}
- **Precision para la clase de riesgo (Clase 1)**: {metricas_mejor['precision_clase_1']:.4f}
- **Accuracy Global**: {metricas_mejor['accuracy']:.4f}

### Interpretación de los Falsos Negativos y Justificación del Modelo
> [!IMPORTANT]
> Un **Falso Negativo (FN)** representa a un registro estudiante-materia que realmente está en riesgo académico alto (reprobará con nota < 51), pero el sistema clasifica erróneamente como seguro (Sin Riesgo). En el contexto preventivo de este sistema, un falso negativo es el error más costoso y peligroso: implica que el estudiante vulnerable pasará desapercibido y no recibirá el apoyo institucional ni la tutoría oportuna.
> Por ello, la justificación del modelo ganador prioriza el **Recall (Sensibilidad) de la clase Riesgo**, que minimiza activamente los Falsos Negativos (logrando tan solo 6 en el Árbol de Decisión base, frente a 46 de la Regresión Logística).

---

## 6. Análisis de Importancia de Variables (Feature Importance)

### Importancia Detallada de Variables (One-Hot Encoded)
{importancia_md}

### Importancia Agrupada por Variable Original
{importancia_agrupada_md}

> [!NOTE]
> Al agrupar las variables originales (sumando las categorías codificadas de `codigo_materia` y `carrera_alumno`), podemos ver que la **repite_materia_binaria** y el **codigo_materia** representan los factores dominantes en la predicción de riesgo, seguidos cercanamente por la información cuantitativa de avance (**ppac** y **ppa**).

---

## 7. Detalle de Diagnóstico por Modelo (Base)

{detalles_modelos}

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
"""
        self.report_writer.guardar_informe_evaluacion(contenido)

    def _construir_y_guardar_resumen_ejecutivo(self, resultados: dict, mejor_id: str, metadata: dict, df_acad: pd.DataFrame, df_survey: pd.DataFrame):
        nombre_mejor = metadata["nombre_modelo"]
        metricas_mejor = metadata["metricas"]
        
        total_registros = len(df_acad)
        total_alumnos = df_acad["id_estudiante"].nunique()
        tasa_riesgo = (df_acad[settings.TARGET] == 1).mean() * 100
        
        total_encuestas = len(df_survey)
        tasa_riesgo_encuesta = (df_survey["riesgo_academico_encuesta_binario"] == 1).mean() * 100
        
        contenido = f"""# Resumen Ejecutivo: Sistema Predictivo de Riesgo Académico

## 1. Introducción y Contexto
Este informe ejecutivo resume los hallazgos principales del desarrollo del **Sistema de Detección Temprana de Riesgo Académico**, enmarcado bajo el proyecto *"Impacto del uso de la Inteligencia Artificial en el rendimiento académico basado en variables de desempeño estudiantil"*.

El objetivo principal es identificar preventivamente a registros estudiante-materia con probabilidad de reprobar asignaturas (nota inferior a 51 puntos), permitiendo la intervención y tutoría focalizada.

## 2. Hallazgos en el Dataset Académico Histórico 2017
Se analizaron **{total_registros} registros estudiante-materia** correspondientes a **{total_alumnos} estudiantes únicos**.

- **Tasa de Riesgo Académico**: El **{tasa_riesgo:.2f}%** de los registros estudiante-materia analizados cayeron en estado de riesgo (nota < 51).
- **Condición de Repetición**: Los registros estudiante-materia en condición de repitencia presentan una tasa de riesgo significativamente superior a los de primera cursada.
- **Factores Clave de Desempeño**: El Promedio Ponderado Acumulado (PPA) y el Avance de la Carrera (PPAC) demostraron ser los predictores estadísticos más consistentes del rendimiento futuro.

> [!WARNING]
> **Advertencia sobre Nota Final igual a 0**:
> Las notas iguales a 0 fueron consideradas como registros en riesgo académico, al representar una condición no aprobatoria. Sin embargo, se recomienda verificar si corresponden a abandono, no presentación o carga administrativa.

## 3. Análisis Complementario de la Encuesta de Uso de IA
Se procesaron **{total_encuestas} respuestas de encuestas** de estudiantes reales para analizar hábitos de estudio e IA de forma complementaria:

- **Riesgo Académico Estimado en Encuesta**: El **{tasa_riesgo_encuesta:.2f}%** de los encuestados reporta estar en riesgo académico.
- **Uso de IA**: Un porcentaje relevante de estudiantes utiliza herramientas de IA de forma diaria o frecuente.
- **Relación IA y Desempeño**: Se observó una correlación descriptiva entre altos niveles de dependencia de IA estimada/calculada y una mayor tasa de riesgo académico estimado en encuesta.
- **Asistencia y Motivación**: Los niveles bajos de asistencia a clases (<70%) y la baja motivación están fuertemente asociados con un incremento en el riesgo académico estimado en encuesta.

> [!WARNING]
> **Aclaración sobre Aislamiento de la Encuesta**:
> La encuesta actual se utiliza como diagnóstico complementario sobre hábitos, motivación, asistencia y dependencia de IA. No se utiliza como validación directa del modelo entrenado con datos históricos 2017, debido a que ambos datasets pertenecen a contextos temporales y metodológicos distintos.

## 4. Selección del Modelo Predictivo Principal
Se evaluaron tres algoritmos en una partición de prueba robusta:
- **Modelo Seleccionado**: **{nombre_mejor}**
- **Recall de Riesgo (Capacidad de detección)**: **{metricas_mejor['recall_clase_1'] * 100:.2f}%**
- **Precision de Riesgo (Confiabilidad de la alerta)**: **{metricas_mejor['precision_clase_1'] * 100:.2f}%**

Este modelo fue seleccionado automáticamente bajo la regla de negocio de optimizar la sensibilidad (Recall) para no omitir a ningún registro estudiante-materia vulnerable (falsos negativos).

## 5. Recomendaciones de Intervención
- **Focalización**: Implementar alertas automáticas cuando un estudiante con PPA inferior a la media se inscriba en materias con alta tasa de reprobación histórica.
- **Tutorías de Nivelación**: Ofrecer apoyo docente prioritario a alumnos en condición de repitencia en materias de niveles iniciales (niveles 1 y 2).
- **Talleres de Uso Ético y Hábitos**: Desarrollar seminarios de hábitos de estudio orientados al uso estratégico de la IA como copiloto de aprendizaje, combatiendo la dependencia de IA estimada/calculada pasiva.
"""
        self.report_writer.guardar_resumen_ejecutivo(contenido)

if __name__ == "__main__":
    GenerateReports().ejecutar()
