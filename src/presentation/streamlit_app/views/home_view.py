import streamlit as st
import pandas as pd
from src.infrastructure.config import settings
from src.presentation.streamlit_app.components.page_header import render_page_header

def obtener_metricas_dataset():
    try:
        clean_path = settings.ACADEMIC_CLEAN_PATH
        if clean_path.exists():
            df = pd.read_csv(clean_path)
            num_registros = len(df)
            num_estudiantes = df["id_estudiante"].nunique()
            num_materias = df["codigo_materia"].nunique()
            return {
                "registros": num_registros,
                "estudiantes": num_estudiantes,
                "materias": num_materias
            }
    except Exception:
        pass
    return None

def render_flow_card(icon_html: str, step_num: str, title: str, description: str):
    st.markdown(f"""
    <div style='background: #ffffff; border-radius: 12px; padding: 20px; border: 1px solid #e2e8f0; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); margin-bottom: 20px; min-height: 170px;'>
        <div style='display: flex; align-items: center; gap: 8px; margin-bottom: 8px;'>
            <div style='display: inline-flex; align-items: center; justify-content: center; height: 28px;'>
                {icon_html}
            </div>
            <span style='font-size: 11px; font-weight: 700; color: #3b82f6; text-transform: uppercase; letter-spacing: 0.5px;'>Fase {step_num}</span>
        </div>
        <h4 style='margin: 0; color: #1e3a8a; font-size: 15px; font-weight: 700;'>{title}</h4>
        <p style='margin: 6px 0 0 0; color: #475569; font-size: 12.5px; line-height: 1.4;'>{description}</p>
    </div>
    """, unsafe_allow_html=True)

def render_home_view():
    render_page_header(
        titulo="Sistema Predictivo de Riesgo Académico Estudiantil",
        subtitulo="Aplicación de ciencia de datos basada en un dataset académico para analizar patrones de rendimiento y estimar riesgo de reprobación mediante Machine Learning.",
        icon_class="bi-mortarboard-fill"
    )
    
    # Inyectar estilos para el layout de la pantalla de inicio
    st.markdown("""
        <style>
        .custom-section {
            background-color: #ffffff;
            border-radius: 12px;
            padding: 24px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            margin-bottom: 25px;
        }
        .metric-label-home {
            font-size: 11.5px;
            color: #64748b;
            text-transform: uppercase;
            font-weight: 600;
            letter-spacing: 0.5px;
            margin-bottom: 5px;
        }
        .metric-value-home {
            font-size: 26px;
            font-weight: 700;
            color: #1e3a8a;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # 1. Mostrar métricas dinámicas si el dataset está disponible
    metricas = obtener_metricas_dataset()
    if metricas:
        st.markdown("""
        <h3 style='color: #1e3a8a; font-size: 1.35rem; margin-top: 10px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-database-fill" style="color: #3b82f6;"></i>
            <span>Estado de los Datos Cargados</span>
        </h3>
        """, unsafe_allow_html=True)
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.markdown(f"""
            <div style='background: #f8fafc; border-radius: 10px; padding: 15px; border: 1px solid #e2e8f0; text-align: center;'>
                <div class="metric-label-home">Registros Académicos</div>
                <div class="metric-value-home">{metricas['registros']:,}</div>
                <div style='font-size: 11px; color: #94a3b8; margin-top: 3px;'>Estudiantes-Materia</div>
            </div>
            """, unsafe_allow_html=True)
        with col_m2:
            st.markdown(f"""
            <div style='background: #f8fafc; border-radius: 10px; padding: 15px; border: 1px solid #e2e8f0; text-align: center;'>
                <div class="metric-label-home">Estudiantes Únicos</div>
                <div class="metric-value-home">{metricas['estudiantes']:,}</div>
                <div style='font-size: 11px; color: #94a3b8; margin-top: 3px;'>Identificados en cohorte</div>
            </div>
            """, unsafe_allow_html=True)
        with col_m3:
            st.markdown(f"""
            <div style='background: #f8fafc; border-radius: 10px; padding: 15px; border: 1px solid #e2e8f0; text-align: center;'>
                <div class="metric-label-home">Asignaturas Registradas</div>
                <div class="metric-value-home">{metricas['materias']}</div>
                <div style='font-size: 11px; color: #94a3b8; margin-top: 3px;'>Materias curriculares</div>
            </div>
            """, unsafe_allow_html=True)
        st.write("")
        
    # 2. Flujo Metodológico del Proyecto (8 Fases)
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.35rem; margin-top: 10px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-arrow-repeat" style="color: #3b82f6;"></i>
        <span>Flujo de Trabajo en Ciencia de Datos</span>
    </h3>
    """, unsafe_allow_html=True)
    
    # Fila 1 del flujo (Fases 1 a 4)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_flow_card('<i class="bi bi-folder-fill" style="font-size: 22px; color: #3b82f6;"></i>', "1", "Dataset Académico", "Carga e ingesta de la base histórica de rendimiento escolar estudiantil.")
    with col2:
        render_flow_card('<i class="bi bi-bar-chart-fill" style="font-size: 22px; color: #3b82f6;"></i>', "2", "Análisis Exploratorio (EDA)", "Inspección visual de correlaciones, notas y variables descriptivas del dataset.")
    with col3:
        render_flow_card('<i class="bi bi-robot" style="font-size: 22px; color: #3b82f6;"></i>', "3", "Encuesta de Uso de IA", "Estudio descriptivo secundario de autopercepción y hábitos de uso de IA.")
    with col4:
        render_flow_card('<i class="bi bi-gear-fill" style="font-size: 22px; color: #3b82f6;"></i>', "4", "Entrenamiento de Modelos", "Ajuste e iteración de hiperparámetros con algoritmos de clasificación supervisada.")
        
    # Fila 2 del flujo (Fases 5 a 8)
    col5, col6, col7, col8 = st.columns(4)
    with col5:
        render_flow_card('<i class="bi bi-graph-up-arrow" style="font-size: 22px; color: #3b82f6;"></i>', "5", "Evaluación Comparativa", "Análisis comparativo de los modelos base frente a alternos libres de leakage.")
    with col6:
        render_flow_card('<i class="bi bi-cpu-fill" style="font-size: 22px; color: #3b82f6;"></i>', "6", "Estimación Individual", "Simulador individual orientativo del nivel de riesgo basado en el avance acumulado.")
    with col7:
        render_flow_card('<i class="bi bi-file-earmark-text-fill" style="font-size: 22px; color: #3b82f6;"></i>', "7", "Reportes y Descargas", "Generación y descarga de resúmenes ejecutivos e informes técnicos completos.")
    with col8:
        render_flow_card('<i class="bi bi-book-fill" style="font-size: 22px; color: #3b82f6;"></i>', "8", "Metodología y Ética", "Fundamentos conceptuales, limitaciones metodológicas y guías de uso responsable.")
 
    st.write("")
    
    # 3. Alcance del Proyecto
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.35rem; margin-top: 10px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-scope" style="color: #3b82f6;"></i>
        <span>Alcance del Proyecto</span>
    </h3>
    """, unsafe_allow_html=True)
    st.markdown(
        "<div class='custom-section'>"
        "<p style='margin: 0; font-size: 14.5px; line-height: 1.6; color: #334155;'>"
        "Esta aplicación es una herramienta interactiva para la exploración de datos y simulación predictiva de Machine Learning. "
        "El predictor de riesgo actúa de acuerdo con los datos recopilados en el historial disponible (PPA, PPAC, nivel de la materia, carrera "
        "y repitencias previas). <strong>El sistema no tiene como objetivo la toma de decisiones definitivas, la automatización de "
        "sanciones, ni reemplaza el análisis cualitativo y pedagógico presencial que realizan los docentes y consejeros.</strong>"
        "</p>"
        "</div>",
        unsafe_allow_html=True
    )
    
    # 4. Mensaje Ético
    st.markdown("""
    <div style='background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%); border-radius: 12px; padding: 22px; border: 1px solid #bfdbfe; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);'>
        <div style='font-size: 16px; font-weight: 700; color: #1e3a8a; margin-bottom: 6px; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-shield-shaded" style="font-size: 1.2rem;"></i> Lineamiento Ético y de Uso Responsable
        </div>
        <p style='margin: 0; font-size: 13.5px; line-height: 1.5; color: #1e3a8a;'>
            El resultado obtenido a través de este simulador predictivo representa un estimador probabilístico e indicativo. 
            <strong>No debe ser utilizado como un etiquetado definitivo o limitación académica para el alumno.</strong> Su propósito 
            es actuar como una señal de alerta preventiva para ofrecer oportunamente tutorías, asesorías y herramientas 
            de reforzamiento educativo.
        </p>
    </div>
    """, unsafe_allow_html=True)

