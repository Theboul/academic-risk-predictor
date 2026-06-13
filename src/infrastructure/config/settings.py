import os
from pathlib import Path
from src.domain.constants import UMBRAL_APROBACION, RANDOM_STATE, TEST_SIZE

# Directorio raíz del proyecto (modelo-predictivo)
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

# Directorios principales
DATA_RAW_DIR = BASE_DIR / "data" / "raw"
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"
MODELS_DIR = BASE_DIR / "models"
REPORTS_DIR = BASE_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

# Asegurar existencia de directorios
for folder in [DATA_RAW_DIR, DATA_PROCESSED_DIR, MODELS_DIR, REPORTS_DIR, FIGURES_DIR]:
    os.makedirs(folder, exist_ok=True)

# Rutas de archivos
ACADEMIC_RAW_PATH = DATA_RAW_DIR / "dataset_2017.csv"
SURVEY_RAW_PATH = DATA_RAW_DIR / "dataset_encuesta_ia.csv"

ACADEMIC_MODEL_PATH = DATA_PROCESSED_DIR / "dataset_academico_modelo.csv"
ACADEMIC_CLEAN_PATH = DATA_PROCESSED_DIR / "dataset_academico_completo_limpio.csv"
SURVEY_MODEL_PATH = DATA_PROCESSED_DIR / "dataset_encuesta_ia_modelo.csv"

MODEL_FINAL_PATH = MODELS_DIR / "modelo_final.pkl"
MODEL_LR_PATH = MODELS_DIR / "modelo_logistic_regression.pkl"
MODEL_DT_PATH = MODELS_DIR / "modelo_decision_tree.pkl"
MODEL_RF_PATH = MODELS_DIR / "modelo_random_forest.pkl"
MODEL_METADATA_PATH = MODELS_DIR / "metadata_modelo.json"

METRICAS_CSV_PATH = REPORTS_DIR / "metricas_modelos.csv"
INFORME_EVALUACION_PATH = REPORTS_DIR / "informe_evaluacion_modelos.md"
RESUMEN_EJECUTIVO_PATH = REPORTS_DIR / "resumen_ejecutivo.md"
REGLAS_DT_PATH = REPORTS_DIR / "reglas_decision_tree.txt"

# Estructura del pipeline de modelado
CATEGORICAS = ["carrera_alumno", "codigo_materia"]
NUMERICAS = ["nivel_materia", "repite_materia_binaria", "ppa", "ppac"]
PREDICTORES = CATEGORICAS + NUMERICAS
TARGET = "riesgo_academico"

# Rejillas de Hiperparámetros para Tuning
PARAM_GRID_DT = {
    "classifier__max_depth": [4, 5, 6, 8, 10],
    "classifier__min_samples_leaf": [10, 20, 50]
}

PARAM_GRID_RF = {
    "classifier__n_estimators": [200],
    "classifier__max_depth": [None, 8, 10, 15],
    "classifier__min_samples_leaf": [5, 10, 20]
}
