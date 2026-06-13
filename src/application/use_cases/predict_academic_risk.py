import pandas as pd
from typing import Dict, Any
from src.infrastructure.repositories.model_repository import ModelRepository
from src.application.services.prediction_service import PredictionService

class PredictAcademicRisk:
    def __init__(self, model_repo: ModelRepository = None):
        self.model_repo = model_repo or ModelRepository()
        self.prediction_service = PredictionService(self.model_repo)

    def ejecutar(
        self,
        carrera_alumno: str,
        codigo_materia: str,
        nivel_materia: int,
        repite_materia_binaria: int,
        ppa: float,
        ppac: float,
        usar_alternativo: bool = False
    ) -> Dict[str, Any]:
        """
        Caso de uso para calcular el riesgo académico de un estudiante en una asignatura.
        Permite seleccionar el modelo alternativo sin repitencia si usar_alternativo = True.
        """
        return self.prediction_service.predecir_con_modelo(
            carrera_alumno=carrera_alumno,
            codigo_materia=codigo_materia,
            nivel_materia=nivel_materia,
            repite_materia_binaria=repite_materia_binaria,
            ppa=ppa,
            ppac=ppac,
            usar_alternativo=usar_alternativo
        )

if __name__ == "__main__":
    import json
    try:
        predictor = PredictAcademicRisk()
        res = predictor.ejecutar(
            carrera_alumno="INF",
            codigo_materia="INF110",
            nivel_materia=1,
            repite_materia_binaria=1,
            ppa=45.0,
            ppac=40.0,
            usar_alternativo=False
        )
        print("Prueba de inferencia exitosa (Modelo Base):")
        print(json.dumps(res, indent=4, ensure_ascii=False))
        
        res_alt = predictor.ejecutar(
            carrera_alumno="INF",
            codigo_materia="INF110",
            nivel_materia=1,
            repite_materia_binaria=1,
            ppa=45.0,
            ppac=40.0,
            usar_alternativo=True
        )
        print("\nPrueba de inferencia exitosa (Modelo Alterno):")
        print(json.dumps(res_alt, indent=4, ensure_ascii=False))
    except Exception as e:
        print(f"Error o modelo no entrenado aún: {e}")

