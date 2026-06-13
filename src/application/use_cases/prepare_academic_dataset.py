import pandas as pd
import numpy as np
import sys
from pathlib import Path

# Configurar rutas
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))
from src.infrastructure.config import settings
from src.infrastructure.repositories.csv_academic_repository import CsvAcademicRepository
from src.domain.rules import academic_risk_rules

class PrepareAcademicDataset:
    def __init__(self, repository: CsvAcademicRepository = None):
        self.repository = repository or CsvAcademicRepository()

    def ejecutar(self) -> None:
        print("Ejecutando caso de uso: Preparar Dataset Académico...")
        
        # Cargar raw
        df = self.repository.cargar_raw()
        
        # Eliminar columnas de índice adicionales (e.g. Unnamed: 0)
        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
        
        # 1. Validar columnas requeridas
        columnas_esperadas = [
            "id_estudiante", "carrera_alumno", "codigo_materia", "materia", 
            "nivel_materia", "repite_materia", "nota_final", "ppa", "ppac", "fecha_inscripcion"
        ]
        columnas_faltantes = [col for col in columnas_esperadas if col not in df.columns]
        if columnas_faltantes:
            raise ValueError(f"Faltan columnas requeridas en el dataset académico raw: {columnas_faltantes}")
            
        print(f"  Dataset académico raw cargado con {len(df)} registros.")
        
        # 2. Convertir nota_final, ppa y ppac a numéricos (los inválidos se hacen NaN)
        df["nota_final"] = pd.to_numeric(df["nota_final"], errors="coerce")
        df["ppa"] = pd.to_numeric(df["ppa"], errors="coerce")
        df["ppac"] = pd.to_numeric(df["ppac"], errors="coerce")
        
        # 3. Eliminar nulos en campos numéricos críticos
        n_nulos = df[["nota_final", "ppa", "ppac"]].isna().any(axis=1).sum()
        if n_nulos > 0:
            print(f"  Advertencia: Eliminando {n_nulos} registros con notas o promedios nulos/inválidos.")
            df = df.dropna(subset=["nota_final", "ppa", "ppac"])
            
        # 4. Crear la variable binaria de repetición (1 si repite > 0, de lo contrario 0)
        df["repite_materia"] = pd.to_numeric(df["repite_materia"], errors="coerce").fillna(0).astype(int)
        df["repite_materia_binaria"] = np.where(df["repite_materia"] > 0, 1, 0)
        
        # 4b. Crear la variable objetivo riesgo_academico basada en reglas del dominio para poder cruzar
        df[settings.TARGET] = df["nota_final"].apply(academic_risk_rules.calcular_riesgo_academico)
        
        # 4c. Validar la variable construida repite_materia_binaria
        print("\n=== VALIDACIÓN DE repite_materia_binaria ===")
        crosstab_abs = pd.crosstab(df["repite_materia_binaria"], df[settings.TARGET], margins=True)
        crosstab_pct = pd.crosstab(df["repite_materia_binaria"], df[settings.TARGET], normalize="index")
        
        print("Tabla Cruzada Absoluta (margins=True):")
        print(crosstab_abs)
        print("\nTabla Cruzada Porcentual (normalize='index'):")
        print(crosstab_pct)
        
        # Confirmaciones impresas
        print("Confirmación: repite_materia_binaria = 0 representa primera cursada.")
        print("Confirmación: repite_materia_binaria = 1 representa repitente (repite_materia > 0).")
        print("============================================\n")
        
        n_multiples = (df["repite_materia"] > 1).sum()
        if n_multiples > 0:
            print(f"  Información: Se mapearon {n_multiples} registros con repitencia recurrente (>1) a 1 (Repitente).")
            
        # 5. Filtrar nivel de materia entre 1 y 9
        df["nivel_materia"] = pd.to_numeric(df["nivel_materia"], errors="coerce")
        invalidos_nivel = (df["nivel_materia"] < 1) | (df["nivel_materia"] > 9) | df["nivel_materia"].isna()
        n_invalidos_nivel = invalidos_nivel.sum()
        if n_invalidos_nivel > 0:
            print(f"  Advertencia: Eliminando {n_invalidos_nivel} registros con nivel fuera de rango (1-9).")
            df = df[~invalidos_nivel]
        df["nivel_materia"] = df["nivel_materia"].astype(int)
        
        # Guardar dataset completo limpio (para gráficos y visualización)
        self.repository.guardar_completo_limpio(df)
        
        # Filtrar columnas requeridas para el modelado
        # id_estudiante se mantiene para el GroupShuffleSplit, pero NO se usará como predictor
        columnas_modelo = ["id_estudiante"] + settings.PREDICTORES + [settings.TARGET]
        df_modelo = df[columnas_modelo].copy()
        
        # Guardar dataset de modelamiento
        self.repository.guardar_modelo_dataset(df_modelo)
        print("Procesamiento académico completado de forma limpia.")
