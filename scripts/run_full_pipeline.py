import sys
from pathlib import Path

# Agregar directorio raíz al sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from src.application.use_cases.prepare_academic_dataset import PrepareAcademicDataset
from src.application.use_cases.prepare_survey_dataset import PrepareSurveyDataset
from src.application.use_cases.train_models import TrainModels
from src.application.use_cases.generate_reports import GenerateReports

def main():
    print("==================================================")
    print("EJECUTANDO PIPELINE COMPLETO DE RIESGO ACADÉMICO")
    print("==================================================")
    
    try:
        # Paso 1: Preparar dataset académico
        print("Paso 1/4: Preparando dataset académico...")
        PrepareAcademicDataset().ejecutar()
        print("--------------------------------------------------")
        
        # Paso 2: Preparar dataset de encuesta
        print("Paso 2/4: Preparando dataset de encuesta...")
        PrepareSurveyDataset().ejecutar()
        print("--------------------------------------------------")
        
        # Paso 3: Entrenar modelos
        print("Paso 3/4: Entrenando modelos (LR, DT, RF) con GridSearchCV...")
        TrainModels().ejecutar()
        print("--------------------------------------------------")
        
        # Paso 4: Evaluar, seleccionar y generar reportes y gráficos
        print("Paso 4/4: Evaluando, seleccionando mejor modelo y generando reportes y gráficos...")
        GenerateReports().ejecutar()
        print("==================================================")
        print("¡PIPELINE EJECUTADO COMPLETAMENTE CON ÉXITO!")
        print("==================================================")
        
    except Exception as e:
        print(f"Error catastrófico durante la ejecución del pipeline: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
