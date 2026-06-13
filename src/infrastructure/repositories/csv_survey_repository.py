import pandas as pd
from pathlib import Path
from src.infrastructure.config import settings

class CsvSurveyRepository:
    def __init__(self, raw_path: Path = settings.SURVEY_RAW_PATH,
                 model_path: Path = settings.SURVEY_MODEL_PATH):
        self.raw_path = raw_path
        self.model_path = model_path

    def cargar_raw(self) -> pd.DataFrame:
        if not self.raw_path.exists():
            raise FileNotFoundError(f"No existe el archivo de encuesta raw en {self.raw_path}")
        return pd.read_csv(self.raw_path)

    def guardar_modelo_dataset(self, df: pd.DataFrame) -> None:
        df.to_csv(self.model_path, index=False)
        print(f"Dataset de encuesta limpio guardado en: {self.model_path}")

    def cargar_modelo_dataset(self) -> pd.DataFrame:
        if not self.model_path.exists():
            raise FileNotFoundError(f"No existe el dataset de encuesta procesado en {self.model_path}")
        return pd.read_csv(self.model_path)
