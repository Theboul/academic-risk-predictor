import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from pathlib import Path
from typing import Any
from src.infrastructure.config import settings

class ChartService:
    def __init__(self, output_dir: Path = settings.FIGURES_DIR):
        self.output_dir = output_dir
        # Asegurar directorio de salida
        os.makedirs(self.output_dir, exist_ok=True)
        self._configurar_estilo()

    def _configurar_estilo(self):
        sns.set_theme(style="whitegrid")
        plt.rcParams["figure.facecolor"] = "#FAFAFA"
        plt.rcParams["axes.facecolor"] = "#FFFFFF"
        plt.rcParams["font.size"] = 10
        plt.rcParams["axes.labelsize"] = 11
        plt.rcParams["axes.titlesize"] = 12

    def _guardar_y_cerrar(self, filename: str):
        path = self.output_dir / filename
        plt.savefig(path, dpi=150, bbox_inches="tight")
        plt.close()
        print(f"Gráfico guardado en: {path}")

    # ================= GRÁFICOS ACADÉMICOS =================
    
    def generar_distribucion_notas(self, df: pd.DataFrame):
        plt.figure(figsize=(8, 5))
        sns.histplot(df["nota_final"], kde=True, color="#2A9D8F", bins=20)
        plt.axvline(x=settings.UMBRAL_APROBACION, color="#E76F51", linestyle="--", linewidth=2,
                    label=f"Umbral de Aprobación ({settings.UMBRAL_APROBACION})")
        plt.title("Distribución de la Nota Final de los Estudiantes", fontweight="bold", pad=15)
        plt.xlabel("Nota Final")
        plt.ylabel("Cantidad de Registros")
        plt.legend()
        self._guardar_y_cerrar("distribucion_notas.png")

    def generar_cantidad_riesgo(self, df: pd.DataFrame):
        plt.figure(figsize=(7, 5))
        ax = sns.countplot(data=df, x=settings.TARGET, palette=["#2A9D8F", "#E76F51"], hue=settings.TARGET, legend=False)
        plt.title("Cantidad de Registros por Estado de Riesgo Académico", fontweight="bold", pad=15)
        plt.xlabel("Estado de Riesgo")
        plt.ylabel("Cantidad de Registros")
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["Sin Riesgo (Nota >= 51)", "En Riesgo (Nota < 51)"])
        
        total = len(df)
        for p in ax.patches:
            height = p.get_height()
            percentage = (height / total) * 100
            ax.annotate(f"{int(height)}\n({percentage:.1f}%)", (p.get_x() + p.get_width() / 2., height + 10),
                        ha="center", va="bottom", fontsize=10, fontweight="semibold")
        self._guardar_y_cerrar("cantidad_riesgo.png")

    def generar_riesgo_por_nivel(self, df: pd.DataFrame):
        plt.figure(figsize=(8, 5))
        counts = df["nivel_materia"].value_counts()
        nivel_riesgo = df.groupby("nivel_materia")[settings.TARGET].mean() * 100
        x_labels = [f"{nivel}\n(n={counts.get(nivel, 0)})" for nivel in nivel_riesgo.index]
        ax = sns.barplot(x=x_labels, y=nivel_riesgo.values, palette="Blues_d", hue=nivel_riesgo.index, legend=False)
        plt.title("Porcentaje de Riesgo Académico según Nivel de la Materia", fontweight="bold", pad=15)
        plt.xlabel("Nivel de la Materia (1 al 9)")
        plt.ylabel("Porcentaje de Registros Estudiante-Materia en Riesgo (%)")
        plt.ylim(0, max(nivel_riesgo.values) + 10)
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("riesgo_por_nivel.png")

    def generar_riesgo_por_carrera(self, df: pd.DataFrame):
        plt.figure(figsize=(8, 5))
        counts = df["carrera_alumno"].value_counts()
        carrera_riesgo = df.groupby("carrera_alumno")[settings.TARGET].mean() * 100
        carrera_riesgo = carrera_riesgo.sort_values(ascending=False)
        x_labels = [f"{carrera}\n(n={counts.get(carrera, 0)})" for carrera in carrera_riesgo.index]
        ax = sns.barplot(x=x_labels, y=carrera_riesgo.values, palette="Oranges_r", hue=carrera_riesgo.index, legend=False)
        plt.title("Porcentaje de Riesgo Académico por Carrera del Alumno", fontweight="bold", pad=15)
        plt.xlabel("Carrera del Estudiante")
        plt.ylabel("Porcentaje de Registros Estudiante-Materia en Riesgo (%)")
        plt.ylim(0, max(carrera_riesgo.values) + 10)
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("riesgo_por_carrera.png")

    def generar_top10_materias_riesgo(self, df: pd.DataFrame, min_registros: int = 30):
        # Filtrar materias con al menos min_registros registros
        counts = df["materia"].value_counts()
        materias_validas = counts[counts >= min_registros].index
        df_filtered = df[df["materia"].isin(materias_validas)]
        
        # Calcular porcentaje de riesgo por materia
        materias_riesgo = df_filtered.groupby("materia")[settings.TARGET].mean() * 100
        materias_riesgo = materias_riesgo.sort_values(ascending=False).head(10)
        
        plt.figure(figsize=(9, 6))
        ax = sns.barplot(x=materias_riesgo.values, y=materias_riesgo.index, palette="Reds_r", hue=materias_riesgo.index, legend=False)
        
        # Título y eje x según especificación del Top 10
        plt.title("Las 10 materias con mayor porcentaje de riesgo académico,\nconsiderando únicamente materias con al menos 30 registros.", fontweight="bold", pad=15, fontsize=11)
        plt.xlabel("Porcentaje de Registros Estudiante-Materia en Riesgo (%)")
        plt.ylabel("Materia")
        
        # Anotar los porcentajes en las barras
        for p in ax.patches:
            width = p.get_width()
            ax.annotate(f"{width:.1f}%", (width + 0.5, p.get_y() + p.get_height() / 2. + 0.15),
                        ha="left", va="center", fontsize=9, fontweight="semibold")
                        
        self._guardar_y_cerrar("top10_materias_riesgo.png")

    def generar_curva_roc(self, y_test: pd.Series, y_prob: np.ndarray):
        from sklearn.metrics import roc_curve, roc_auc_score
        
        fpr, tpr, _ = roc_curve(y_test, y_prob)
        auc_score = roc_auc_score(y_test, y_prob)
        
        plt.figure(figsize=(7, 6))
        plt.plot(fpr, tpr, color="#2A9D8F", label=f"Curva ROC (AUC = {auc_score:.4f})", linewidth=2.5)
        plt.plot([0, 1], [0, 1], color="#E76F51", linestyle="--", label="Azar (AUC = 0.50)")
        plt.title("Curva ROC del Modelo Final", fontweight="bold", pad=15)
        plt.xlabel("Tasa de Falsos Positivos (1 - Especificidad)")
        plt.ylabel("Tasa de Verdaderos Positivos (Recall)")
        plt.legend(loc="lower right")
        
        self._guardar_y_cerrar("curva_roc_modelo_final.png")

    def generar_riesgo_por_repite(self, df: pd.DataFrame):
        plt.figure(figsize=(6, 5))
        repite_col = "repite_materia_binaria" if "repite_materia_binaria" in df.columns else "repite_materia"
        repite_riesgo = df.groupby(repite_col)[settings.TARGET].mean() * 100
        ax = sns.barplot(x=repite_riesgo.index, y=repite_riesgo.values, palette="coolwarm", hue=repite_riesgo.index, legend=False)
        plt.title("Porcentaje de Riesgo Académico según Condición de Repetición", fontweight="bold", pad=15)
        plt.xlabel("¿Está Repitiendo la Materia?")
        plt.ylabel("Porcentaje de Registros Estudiante-Materia en Riesgo (%)")
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["Primera Cursada (0)", "Repitiendo (1)"])
        plt.ylim(0, max(repite_riesgo.values) + 15)
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 1),
                        ha="center", va="bottom", fontsize=10, fontweight="bold")
        self._guardar_y_cerrar("riesgo_por_repite.png")

    def generar_ppa_vs_riesgo(self, df: pd.DataFrame):
        plt.figure(figsize=(8, 6))
        sns.boxplot(data=df, x=settings.TARGET, y="ppa", palette=["#2A9D8F", "#E76F51"], hue=settings.TARGET, legend=False)
        plt.title("Distribución del Promedio Ponderado Acumulado (PPA) según Riesgo", fontweight="bold", pad=15)
        plt.xlabel("Estado de Riesgo")
        plt.ylabel("PPA (Promedio Ponderado)")
        plt.xticks([0, 1], ["Sin Riesgo", "En Riesgo"])
        self._guardar_y_cerrar("ppa_vs_riesgo.png")

    def generar_ppac_vs_riesgo(self, df: pd.DataFrame):
        plt.figure(figsize=(8, 6))
        sns.boxplot(data=df, x=settings.TARGET, y="ppac", palette=["#2A9D8F", "#E76F51"], hue=settings.TARGET, legend=False)
        plt.title("Distribución del Avance Académico (PPAC) según Riesgo", fontweight="bold", pad=15)
        plt.xlabel("Estado de Riesgo")
        plt.ylabel("PPAC (Promedio de Avance)")
        plt.xticks([0, 1], ["Sin Riesgo", "En Riesgo"])
        self._guardar_y_cerrar("ppac_vs_riesgo.png")

    def generar_matriz_confusion(self, cm: np.ndarray):
        plt.figure(figsize=(7, 6))
        sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False,
                    xticklabels=["Sin Riesgo", "En Riesgo"],
                    yticklabels=["Sin Riesgo", "En Riesgo"],
                    annot_kws={"size": 13, "weight": "bold"})
        plt.title("Matriz de Confusión - Modelo Seleccionado", fontweight="bold", pad=15)
        plt.xlabel("Clase Predicha", fontsize=11)
        plt.ylabel("Clase Real", fontsize=11)
        self._guardar_y_cerrar("matriz_confusion_modelo_final.png")

    def generar_importancia_variables(self, df_importances: pd.DataFrame):
        plt.figure(figsize=(9, 6))
        sns.barplot(data=df_importances.head(15), x="Importancia", y="Variable", palette="viridis", hue="Variable", legend=False)
        plt.title("Importancia de Variables (Feature Importance)", fontweight="bold", pad=15)
        plt.xlabel("Importancia Relativa")
        plt.ylabel("Variable")
        self._guardar_y_cerrar("importancia_variables.png")

    def generar_importancia_variables_agrupada(self, df_importances: pd.DataFrame):
        plt.figure(figsize=(9, 5))
        sns.barplot(data=df_importances, x="Importancia", y="Variable", palette="viridis", hue="Variable", legend=False)
        plt.title("Importancia Agrupada de Variables por Atributo Original", fontweight="bold", pad=15)
        plt.xlabel("Importancia Relativa Acumulada")
        plt.ylabel("Atributo Original")
        self._guardar_y_cerrar("importancia_variables_agrupadas.png")

    # ================= GRÁFICOS DE LA ENCUESTA =================

    def generar_graficos_encuesta(self, df: pd.DataFrame):
        # 1. Riesgo por Dependencia de IA
        plt.figure(figsize=(8, 5))
        dep_riesgo = df.groupby("dependencia_ia_desc")["riesgo_academico_encuesta_binario"].mean() * 100
        orden_dep = ["Ninguna", "Baja", "Media", "Alta"]
        dep_riesgo = dep_riesgo.reindex(orden_dep).fillna(0)
        counts_dep = df["dependencia_ia_desc"].value_counts()
        x_labels_dep = [f"{dep}\n(n={counts_dep.get(dep, 0)})" for dep in orden_dep]
        ax = sns.barplot(x=x_labels_dep, y=dep_riesgo.values, palette="magma", hue=x_labels_dep, legend=False)
        plt.title("Riesgo Académico Estimado en Encuesta por Dependencia de IA Estimada/Calculada", fontweight="bold", pad=15)
        plt.xlabel("Nivel de Dependencia de IA Estimada/Calculada")
        plt.ylabel("Riesgo Académico Estimado en Encuesta (%)")
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("encuesta_riesgo_por_dependencia_ia.png")

        # 2. Riesgo por Asistencia
        plt.figure(figsize=(8, 5))
        asist_riesgo = df.groupby("asistencia_desc")["riesgo_academico_encuesta_binario"].mean() * 100
        orden_asist = ["Muy Baja (<50%)", "Baja (50-70%)", "Media (70-85%)", "Alta (>85%)"]
        asist_riesgo = asist_riesgo.reindex(orden_asist).fillna(0)
        counts_asist = df["asistencia_desc"].value_counts()
        x_labels_asist = [f"{asist}\n(n={counts_asist.get(asist, 0)})" for asist in orden_asist]
        ax = sns.barplot(x=x_labels_asist, y=asist_riesgo.values, palette="mako", hue=x_labels_asist, legend=False)
        plt.title("Riesgo Académico Estimado en Encuesta por Nivel de Asistencia", fontweight="bold", pad=15)
        plt.xlabel("Nivel de Asistencia")
        plt.ylabel("Riesgo Académico Estimado en Encuesta (%)")
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("encuesta_riesgo_por_asistencia.png")

        # 3. Riesgo por Motivación
        plt.figure(figsize=(8, 5))
        mot_riesgo = df.groupby("motivacion_desc")["riesgo_academico_encuesta_binario"].mean() * 100
        orden_mot = ["Muy Baja", "Baja", "Media", "Alta", "Muy Alta"]
        mot_riesgo = mot_riesgo.reindex(orden_mot).fillna(0)
        counts_mot = df["motivacion_desc"].value_counts()
        x_labels_mot = [f"{mot}\n(n={counts_mot.get(mot, 0)})" for mot in orden_mot]
        ax = sns.barplot(x=x_labels_mot, y=mot_riesgo.values, palette="crest", hue=x_labels_mot, legend=False)
        plt.title("Riesgo Académico Estimado en Encuesta por Nivel de Motivación", fontweight="bold", pad=15)
        plt.xlabel("Nivel de Motivación")
        plt.ylabel("Riesgo Académico Estimado en Encuesta (%)")
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("encuesta_riesgo_por_motivacion.png")

        # 4. Frecuencia de Uso de IA
        plt.figure(figsize=(8, 5))
        orden_frec = ["Nunca", "Raramente", "A veces", "Frecuentemente", "Diariamente"]
        frec_counts = df["frecuencia_uso_ia_desc"].value_counts().reindex(orden_frec, fill_value=0)
        sns.barplot(x=frec_counts.index, y=frec_counts.values, palette="viridis", hue=frec_counts.index, legend=False)
        plt.title("Frecuencia de Uso de Inteligencia Artificial en Estudiantes", fontweight="bold", pad=15)
        plt.xlabel("Frecuencia de Uso")
        plt.ylabel("Cantidad de Estudiantes")
        self._guardar_y_cerrar("encuesta_frecuencia_uso_ia.png")

        # 5. Distribución de Dependencia de IA
        plt.figure(figsize=(7, 5))
        dep_counts = df["dependencia_ia_desc"].value_counts().reindex(orden_dep, fill_value=0)
        sns.barplot(x=dep_counts.index, y=dep_counts.values, palette="rocket", hue=dep_counts.index, legend=False)
        plt.title("Distribución de la Dependencia de IA Estimada/Calculada", fontweight="bold", pad=15)
        plt.xlabel("Dependencia de IA Estimada/Calculada")
        plt.ylabel("Cantidad de Estudiantes")
        self._guardar_y_cerrar("encuesta_distribucion_dependencia.png")

        # 6. Distribución de Motivación
        plt.figure(figsize=(7, 5))
        mot_counts = df["motivacion_desc"].value_counts().reindex(orden_mot, fill_value=0)
        sns.barplot(x=mot_counts.index, y=mot_counts.values, palette="cubehelix", hue=mot_counts.index, legend=False)
        plt.title("Distribución del Nivel de Motivación de Estudiantes", fontweight="bold", pad=15)
        plt.xlabel("Nivel de Motivación")
        plt.ylabel("Cantidad de Estudiantes")
        self._guardar_y_cerrar("encuesta_distribucion_motivacion.png")

        # 7. Distribución de Asistencia
        plt.figure(figsize=(7, 5))
        asist_counts = df["asistencia_desc"].value_counts().reindex(orden_asist, fill_value=0)
        sns.barplot(x=asist_counts.index, y=asist_counts.values, palette="mako", hue=asist_counts.index, legend=False)
        plt.title("Distribución de Niveles de Asistencia", fontweight="bold", pad=15)
        plt.xlabel("Rango de Asistencia")
        plt.ylabel("Cantidad de Estudiantes")
        self._guardar_y_cerrar("encuesta_distribucion_asistencia.png")

        # 8. Riesgo estimado por frecuencia de uso de IA
        plt.figure(figsize=(8, 5))
        frec_riesgo = df.groupby("frecuencia_uso_ia_desc")["riesgo_academico_encuesta_binario"].mean() * 100
        frec_riesgo = frec_riesgo.reindex(orden_frec).fillna(0)
        counts_frec = df["frecuencia_uso_ia_desc"].value_counts()
        x_labels_frec = [f"{frec}\n(n={counts_frec.get(frec, 0)})" for frec in orden_frec]
        ax = sns.barplot(x=x_labels_frec, y=frec_riesgo.values, palette="viridis", hue=x_labels_frec, legend=False)
        plt.title("Riesgo Académico Estimado en Encuesta por Frecuencia de Uso de IA", fontweight="bold", pad=15)
        plt.xlabel("Frecuencia de Uso")
        plt.ylabel("Riesgo Académico Estimado en Encuesta (%)")
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{height:.1f}%", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="semibold")
        self._guardar_y_cerrar("encuesta_riesgo_por_frecuencia_ia.png")

        # 9. Distribución de promedio_actual_estimado
        plt.figure(figsize=(8, 5))
        sns.histplot(df["promedio_actual"], kde=True, color="#F4A261", bins=15)
        plt.title("Distribución del PPA Declarado Estimado (Encuesta)", fontweight="bold", pad=15)
        plt.xlabel("PPA Declarado Estimado")
        plt.ylabel("Cantidad de Respuestas")
        self._guardar_y_cerrar("encuesta_distribucion_promedio.png")

        # 10. Relación entre materias_reprobadas_num y riesgo_academico_encuesta
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="riesgo_academico_encuesta_binario", y="materias_reprobadas_num", palette="flare", hue="riesgo_academico_encuesta_binario", legend=False)
        plt.title("Materias Reprobadas según Riesgo Académico Estimado en Encuesta", fontweight="bold", pad=15)
        plt.xlabel("Riesgo Académico Estimado en Encuesta")
        plt.ylabel("Cantidad de Materias Reprobadas")
        plt.xticks([0, 1], ["Sin Riesgo", "En Riesgo"])
        self._guardar_y_cerrar("encuesta_reprobadas_vs_riesgo.png")

        # 11. Heatmap de Correlaciones (Spearman)
        plt.figure(figsize=(9, 7))
        columnas_corr = [
            "frecuencia_uso_ia", "dependencia_ia", "asistencia", 
            "motivacion", "horas_estudio_semana", "promedio_actual", "materias_reprobadas"
        ]
        df_corr = df[columnas_corr].rename(columns={
            "frecuencia_uso_ia": "Frecuencia IA",
            "dependencia_ia": "Dependencia IA",
            "asistencia": "Asistencia",
            "motivacion": "Motivación",
            "horas_estudio_semana": "Horas Estudio/Sem",
            "promedio_actual": "PPA Declarado",
            "materias_reprobadas": "Materias Reprobadas"
        })
        corr_matrix = df_corr.corr(method="spearman")
        sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f",
                    cbar=True, annot_kws={"size": 10, "weight": "bold"})
        plt.title("Matriz de Correlación de Spearman (Datos de Encuesta)", fontweight="bold", pad=15)
        self._guardar_y_cerrar("encuesta_matriz_correlacion.png")

        # 12. Perfil de Uso de IA
        plt.figure(figsize=(8, 5))
        orden_perfil = ["Uso Bajo", "Uso Moderado Autónomo", "Uso Moderado Dependiente", "Uso Alto Autónomo", "Uso Alto Dependiente"]
        perfil_counts = df["perfil_uso_ia"].value_counts().reindex(orden_perfil, fill_value=0)
        ax = sns.barplot(x=perfil_counts.index, y=perfil_counts.values, palette="viridis", hue=perfil_counts.index, legend=False)
        plt.title("Distribución de Perfiles Descriptivos de Uso de IA", fontweight="bold", pad=15)
        plt.xlabel("Perfil de Uso de IA")
        plt.ylabel("Cantidad de Estudiantes")
        plt.xticks(rotation=15)
        for p in ax.patches:
            height = p.get_height()
            ax.annotate(f"{int(height)}", (p.get_x() + p.get_width() / 2., height + 0.5),
                        ha="center", va="bottom", fontsize=9, fontweight="bold")
        self._guardar_y_cerrar("encuesta_perfil_uso_ia.png")

        # 13. Frecuencia de IA vs Horas de estudio semanal
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="frecuencia_uso_ia_desc", y="horas_estudio_semana", order=orden_frec, palette="GnBu", hue="frecuencia_uso_ia_desc", legend=False)
        plt.title("Horas de Estudio Semanales según Frecuencia de Uso de IA", fontweight="bold", pad=15)
        plt.xlabel("Frecuencia de Uso de IA")
        plt.ylabel("Horas de Estudio Semanales")
        self._guardar_y_cerrar("encuesta_ia_vs_horas_estudio.png")

        # 14. Frecuencia de IA vs Grado de dependencia tecnológica
        fig, ax = plt.subplots(figsize=(9, 5))
        df_ct = pd.crosstab(df["frecuencia_uso_ia_desc"], df["dependencia_ia_desc"], normalize="index") * 100
        df_ct = df_ct.reindex(orden_frec)
        # Asegurar orden de columnas
        df_ct = df_ct.reindex(columns=orden_dep, fill_value=0)
        df_ct.plot(kind="bar", stacked=True, ax=ax, colormap="plasma")
        plt.title("Nivel de Dependencia Tecnológica según Frecuencia de Uso de IA", fontweight="bold", pad=15)
        plt.xlabel("Frecuencia de Uso de IA")
        plt.ylabel("Porcentaje de Estudiantes (%)")
        plt.legend(title="Dependencia de IA", loc="upper left", bbox_to_anchor=(1, 1))
        plt.tight_layout()
        self._guardar_y_cerrar("encuesta_ia_vs_dependencia.png")

