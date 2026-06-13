import sys
from pathlib import Path

# Agregar directorio raíz al sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from src.application.use_cases.prepare_academic_dataset import PrepareAcademicDataset

def main():
    try:
        PrepareAcademicDataset().ejecutar()
    except Exception as e:
        print(f"Error preparando dataset académico: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
