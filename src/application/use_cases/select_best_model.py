import pandas as pd
from src.infrastructure.config import settings
from src.infrastructure.repositories.model_repository import ModelRepository
from src.infrastructure.reports.report_writer import ReportWriter

class SelectBestModel:
    def __init__(
        self,
        model_repo: ModelRepository = None,
        report_writer: ReportWriter = None
    ):
        self.model_repo = model_repo or ModelRepository()
        self.report_writer = report_writer or ReportWriter()

    def ejecutar(self) -> str:
        print("Ejecutando caso de uso: Seleccionar Mejor Modelo...")
        
        # 1. Cargar métricas CSV
        metrics_csv_path = settings.METRICAS_CSV_PATH
        if not metrics_csv_path.exists():
            raise FileNotFoundError(f"No existe el archivo de métricas en {metrics_csv_path}. Ejecuta la evaluación primero.")
            
        df_metrics = pd.read_csv(metrics_csv_path)
        
        # 2. Aplicar lógica de selección
        # Prioridad: Recall Test (Riesgo) desc, F1-Score Test (Riesgo) desc, menor falsos negativos (que es equivalente a mayor recall)
        col_recall = "Recall Test (Riesgo)"
        col_f1 = "F1-Score Test (Riesgo)"
        col_accuracy = "Accuracy Test"
        col_precision = "Precision Test (Riesgo)"
        
        df_sorted = df_metrics.sort_values(
            by=[col_recall, col_f1], 
            ascending=[False, False]
        )
        
        mejor_fila = df_sorted.iloc[0]
        mejor_nombre_legible = mejor_fila["Modelo"]
        
        # Mapear a identificador interno
        mapeo = {
            "Logistic Regression": "logistic_regression",
            "Decision Tree": "decision_tree",
            "Random Forest": "random_forest"
        }
        
        mejor_id = mapeo.get(mejor_nombre_legible)
        if not mejor_id:
            raise ValueError(f"Modelo desconocido: {mejor_nombre_legible}")
            
        print(f"  El mejor modelo seleccionado es: {mejor_nombre_legible} (ID: {mejor_id})")
        print(f"    Recall: {mejor_fila[col_recall]}")
        print(f"    F1-Score: {mejor_fila[col_f1]}")
        
        # 3. Cargar el pipeline correspondiente y guardarlo como final
        pipeline_ganador = self.model_repo.cargar_modelo(mejor_id)
        self.model_repo.guardar_modelo_final(pipeline_ganador)
        
        # 4. Guardar metadatos en json
        metadata = {
            "modelo_seleccionado": mejor_id,
            "nombre_modelo": mejor_nombre_legible,
            "metricas": {
                "recall_clase_1": float(mejor_fila[col_recall]),
                "f1_score_clase_1": float(mejor_fila[col_f1]),
                "accuracy": float(mejor_fila[col_accuracy]),
                "precision_clase_1": float(mejor_fila[col_precision])
            }
        }
        self.model_repo.guardar_metadata(metadata)
        
        print("Selección del mejor modelo finalizada con éxito.")
        return mejor_id

if __name__ == "__main__":
    SelectBestModel().ejecutar()
