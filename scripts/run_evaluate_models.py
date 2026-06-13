import sys
from pathlib import Path

# Agregar directorio raíz al sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from src.application.use_cases.evaluate_models import EvaluateModels

def main():
    try:
        EvaluateModels().ejecutar()
    except Exception as e:
        print(f"Error evaluando modelos: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
