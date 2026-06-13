import pandas as pd
from pathlib import Path
from src.infrastructure.config import settings

class ReportWriter:
    def __init__(self):
        self.metrics_path = settings.METRICAS_CSV_PATH
        self.informe_path = settings.INFORME_EVALUACION_PATH
        self.resumen_path = settings.RESUMEN_EJECUTIVO_PATH
        self.reglas_path = settings.REGLAS_DT_PATH

    def guardar_metricas_csv(self, df_metricas: pd.DataFrame) -> None:
        df_metricas.to_csv(self.metrics_path, index=False)
        print(f"Métricas en CSV guardadas en: {self.metrics_path}")

    def guardar_informe_evaluacion(self, contenido: str) -> None:
        with open(self.informe_path, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"Informe técnico de evaluación guardado en: {self.informe_path}")

    def guardar_resumen_ejecutivo(self, contenido: str) -> None:
        with open(self.resumen_path, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"Resumen ejecutivo guardado en: {self.resumen_path}")

    def guardar_reglas_decision_tree(self, contenido: str) -> None:
        with open(self.reglas_path, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"Reglas de decisión exportadas en: {self.reglas_path}")
