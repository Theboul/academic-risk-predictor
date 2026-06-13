import joblib
import json
from pathlib import Path
from typing import Any
from src.infrastructure.config import settings

class ModelRepository:
    def __init__(self, models_dir: Path = settings.MODELS_DIR):
        self.models_dir = models_dir
        self.final_path = settings.MODEL_FINAL_PATH
        self.metadata_path = settings.MODEL_METADATA_PATH

    def guardar_modelo(self, nombre: str, pipeline: Any) -> None:
        ruta = self.models_dir / f"modelo_{nombre}.pkl"
        joblib.dump(pipeline, ruta)
        print(f"Modelo [{nombre}] guardado en: {ruta}")

    def cargar_modelo(self, nombre: str) -> Any:
        ruta = self.models_dir / f"modelo_{nombre}.pkl"
        if not ruta.exists():
            raise FileNotFoundError(f"No existe el modelo {nombre} en {ruta}")
        return joblib.load(ruta)

    def guardar_modelo_final(self, pipeline: Any) -> None:
        joblib.dump(pipeline, self.final_path)
        print(f"Modelo final copiado en: {self.final_path}")

    def cargar_modelo_final(self) -> Any:
        if not self.final_path.exists():
            raise FileNotFoundError(f"No existe el modelo final serializado en {self.final_path}")
        return joblib.load(self.final_path)

    def guardar_metadata(self, metadata: dict) -> None:
        with open(self.metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4, ensure_ascii=False)
        print(f"Metadatos del modelo guardados en: {self.metadata_path}")

    def cargar_metadata(self) -> dict:
        if not self.metadata_path.exists():
            raise FileNotFoundError(f"No existe el archivo de metadatos en {self.metadata_path}")
        with open(self.metadata_path, "r", encoding="utf-8") as f:
            return json.load(f)
