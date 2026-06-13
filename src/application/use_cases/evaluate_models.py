import pandas as pd
import numpy as np
from sklearn.model_selection import GroupShuffleSplit, GroupKFold, cross_val_score
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report, confusion_matrix, roc_auc_score
from src.infrastructure.config import settings
from src.infrastructure.repositories.csv_academic_repository import CsvAcademicRepository
from src.infrastructure.repositories.model_repository import ModelRepository
from src.infrastructure.reports.report_writer import ReportWriter
from src.application.services.preprocessing_service import PreprocessingService

class EvaluateModels:
    def __init__(
        self,
        academic_repo: CsvAcademicRepository = None,
        model_repo: ModelRepository = None,
        preproc_service: PreprocessingService = None,
        report_writer: ReportWriter = None
    ):
        self.academic_repo = academic_repo or CsvAcademicRepository()
        self.model_repo = model_repo or ModelRepository()
        self.preproc_service = preproc_service or PreprocessingService()
        self.report_writer = report_writer or ReportWriter()

    def ejecutar(self) -> dict:
        print("Ejecutando caso de uso: Evaluar Modelos...")
        
        # 1. Cargar dataset de modelamiento
        df = self.academic_repo.cargar_modelo_dataset()
        X, y, groups = self.preproc_service.separar_predictores_y_objetivo(df)
        
        # 2. Re-crear GroupShuffleSplit para extraer el conjunto de prueba idéntico
        gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=settings.RANDOM_STATE)
        train_idx, test_idx = next(gss.split(df, y, groups=groups))
        
        X_train, y_train = X.iloc[train_idx], y.iloc[train_idx]
        groups_train = groups.iloc[train_idx]
        X_test, y_test = X.iloc[test_idx], y.iloc[test_idx]
        
        nombres = [
            "logistic_regression", "decision_tree", "random_forest",
            "logistic_regression_alt", "decision_tree_alt", "random_forest_alt"
        ]
        resultados = {}
        datos_tabla = []
        
        for nombre in nombres:
            print(f"  Evaluando modelo: {nombre}...")
            pipeline = self.model_repo.cargar_modelo(nombre)
            
            # Predicciones de prueba
            y_pred = pipeline.predict(X_test)
            y_prob = pipeline.predict_proba(X_test)[:, 1] if hasattr(pipeline, "predict_proba") else None
            
            # Métricas de prueba
            accuracy_test = accuracy_score(y_test, y_pred)
            precision_test, recall_test, f1_test, _ = precision_recall_fscore_support(y_test, y_pred, average="binary", pos_label=1)
            roc_auc_test = roc_auc_score(y_test, y_prob) if y_prob is not None else 0.5
            cm_test = confusion_matrix(y_test, y_pred)
            report_test = classification_report(y_test, y_pred, target_names=["Sin Riesgo", "Riesgo"])
            
            # Falsos Negativos (Riesgo omitido - FN)
            falsos_negativos = int(cm_test[1][0])
            
            # Predicciones de entrenamiento para verificar sobreajuste
            y_pred_train = pipeline.predict(X_train)
            y_prob_train = pipeline.predict_proba(X_train)[:, 1] if hasattr(pipeline, "predict_proba") else None
            
            accuracy_train = accuracy_score(y_train, y_pred_train)
            _, recall_train, f1_train, _ = precision_recall_fscore_support(y_train, y_pred_train, average="binary", pos_label=1)
            roc_auc_train = roc_auc_score(y_train, y_prob_train) if y_prob_train is not None else 0.5
            
            # Estabilidad por validación cruzada con GroupKFold (n_splits=5)
            # Evaluamos la estabilidad en el conjunto de entrenamiento
            gkf = GroupKFold(n_splits=5)
            cv_scores = cross_val_score(pipeline, X_train, y_train, groups=groups_train, cv=gkf, scoring="recall")
            cv_mean = cv_scores.mean()
            cv_std = cv_scores.std()
            
            resultados[nombre] = {
                "modelo": nombre,
                "accuracy": accuracy_test,
                "precision_clase_1": precision_test,
                "recall_clase_1": recall_test,
                "f1_clase_1": f1_test,
                "roc_auc_test": roc_auc_test,
                "matriz_confusion": cm_test,
                "classification_report": report_test,
                "falsos_negativos": falsos_negativos,
                "y_pred": y_pred,
                "y_prob": y_prob,
                
                # Métricas de entrenamiento
                "accuracy_train": accuracy_train,
                "recall_train": recall_train,
                "f1_train": f1_train,
                "roc_auc_train": roc_auc_train,
                
                # Estabilidad
                "cv_recall_mean": cv_mean,
                "cv_recall_std": cv_std
            }
            
            # Formatear nombre para visualización
            display_name = nombre.replace("_", " ").title()
            if "_alt" in nombre:
                display_name = display_name.replace(" Alt", " (Sin Repitencia)")
            
            datos_tabla.append({
                "Modelo": display_name,
                "Accuracy Test": round(accuracy_test, 4),
                "Accuracy Train": round(accuracy_train, 4),
                "Precision Test (Riesgo)": round(precision_test, 4),
                "Recall Test (Riesgo)": round(recall_test, 4),
                "Recall Train (Riesgo)": round(recall_train, 4),
                "F1-Score Test (Riesgo)": round(f1_test, 4),
                "F1-Score Train (Riesgo)": round(f1_train, 4),
                "ROC-AUC Test": round(roc_auc_test, 4),
                "Falsos Negativos (Test)": falsos_negativos,
                "CV Recall Mean": round(cv_mean, 4),
                "CV Recall Std": round(cv_std, 4)
            })
            
        # 3. Guardar métricas en CSV
        df_metricas = pd.DataFrame(datos_tabla)
        self.report_writer.guardar_metricas_csv(df_metricas)
        
        print("Evaluación de todos los modelos finalizada con éxito.")
        return resultados

if __name__ == "__main__":
    EvaluateModels().ejecutar()
