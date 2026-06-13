import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from src.infrastructure.config import settings
from src.infrastructure.repositories.csv_academic_repository import CsvAcademicRepository
from src.infrastructure.repositories.model_repository import ModelRepository
from src.application.services.preprocessing_service import PreprocessingService
from src.application.services.model_training_service import ModelTrainingService

class TrainModels:
    def __init__(
        self,
        academic_repo: CsvAcademicRepository = None,
        model_repo: ModelRepository = None,
        preproc_service: PreprocessingService = None,
        train_service: ModelTrainingService = None
    ):
        self.academic_repo = academic_repo or CsvAcademicRepository()
        self.model_repo = model_repo or ModelRepository()
        self.preproc_service = preproc_service or PreprocessingService()
        self.train_service = train_service or ModelTrainingService()

    def ejecutar(self) -> None:
        print("Ejecutando caso de uso: Entrenar Modelos...")
        
        # 1. Cargar dataset de modelamiento
        df = self.academic_repo.cargar_modelo_dataset()
        print(f"  Cargados {len(df)} registros para entrenamiento.")
        
        # 2. Separar predictores, target y grupos
        X, y, groups = self.preproc_service.separar_predictores_y_objetivo(df)
        
        # 3. Realizar GroupShuffleSplit para train/test
        gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=settings.RANDOM_STATE)
        train_idx, test_idx = next(gss.split(df, y, groups=groups))
        
        X_train, y_train = X.iloc[train_idx], y.iloc[train_idx]
        groups_train = groups.iloc[train_idx]
        
        print(f"  Partición de datos mediante GroupShuffleSplit:")
        print(f"    Entrenamiento: {len(X_train)} registros (estudiantes únicos: {groups_train.nunique()})")
        print(f"    Prueba: {len(test_idx)} registros (estudiantes únicos: {groups.iloc[test_idx].nunique()})")
        
        # 4. Entrenar modelos estándar (con repite_materia_binaria)
        print("  Entrenando Regresión Logística estándar...")
        lr_pipeline = self.train_service.entrenar_logistic_regression(X_train, y_train)
        self.model_repo.guardar_modelo("logistic_regression", lr_pipeline)
        
        print("  Entrenando Árbol de Decisión estándar con ajuste de hiperparámetros...")
        dt_pipeline = self.train_service.entrenar_con_tuning_decision_tree(X_train, y_train, groups_train)
        self.model_repo.guardar_modelo("decision_tree", dt_pipeline)
        
        print("  Entrenando Random Forest estándar con ajuste de hiperparámetros...")
        rf_pipeline = self.train_service.entrenar_con_tuning_random_forest(X_train, y_train, groups_train)
        self.model_repo.guardar_modelo("random_forest", rf_pipeline)
        
        # 5. Entrenar modelos alternativos (sin repite_materia_binaria)
        print("  [Alternativo] Identificando variables numéricas sin repite_materia_binaria...")
        numericas_alt = [col for col in settings.NUMERICAS if col != "repite_materia_binaria"]
        
        print("  [Alternativo] Entrenando Regresión Logística...")
        lr_pipeline_alt = self.train_service.entrenar_logistic_regression(
            X_train, y_train, numericas=numericas_alt
        )
        self.model_repo.guardar_modelo("logistic_regression_alt", lr_pipeline_alt)
        
        print("  [Alternativo] Entrenando Árbol de Decisión...")
        dt_pipeline_alt = self.train_service.entrenar_con_tuning_decision_tree(
            X_train, y_train, groups_train, numericas=numericas_alt
        )
        self.model_repo.guardar_modelo("decision_tree_alt", dt_pipeline_alt)
        
        print("  [Alternativo] Entrenando Random Forest...")
        rf_pipeline_alt = self.train_service.entrenar_con_tuning_random_forest(
            X_train, y_train, groups_train, numericas=numericas_alt
        )
        self.model_repo.guardar_modelo("random_forest_alt", rf_pipeline_alt)
        
        print("Entrenamiento de todos los modelos completado de forma exitosa.")

if __name__ == "__main__":
    TrainModels().ejecutar()
