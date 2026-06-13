import pandas as pd
from pathlib import Path
from src.infrastructure.config import settings

class CsvAcademicRepository:
    def __init__(self, raw_path: Path = settings.ACADEMIC_RAW_PATH, 
                 model_path: Path = settings.ACADEMIC_MODEL_PATH,
                 clean_path: Path = settings.ACADEMIC_CLEAN_PATH):
        self.raw_path = raw_path
        self.model_path = model_path
        self.clean_path = clean_path

    def cargar_raw(self) -> pd.DataFrame:
        if not self.raw_path.exists():
            raise FileNotFoundError(f"No existe el archivo académico raw en {self.raw_path}")
        return pd.read_csv(self.raw_path)

    def guardar_modelo_dataset(self, df: pd.DataFrame) -> None:
        df.to_csv(self.model_path, index=False)
        print(f"Dataset de modelamiento guardado en: {self.model_path}")

    def guardar_completo_limpio(self, df: pd.DataFrame) -> None:
        df.to_csv(self.clean_path, index=False)
        print(f"Dataset limpio completo guardado en: {self.clean_path}")

    def cargar_modelo_dataset(self) -> pd.DataFrame:
        if not self.model_path.exists():
            raise FileNotFoundError(f"No existe el dataset de modelamiento en {self.model_path}")
        return pd.read_csv(self.model_path)

    def cargar_completo_limpio(self) -> pd.DataFrame:
        if not self.clean_path.exists():
            raise FileNotFoundError(f"No existe el dataset limpio completo en {self.clean_path}")
        return pd.read_csv(self.clean_path)
