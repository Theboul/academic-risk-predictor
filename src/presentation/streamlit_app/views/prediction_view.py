import streamlit as st
import pandas as pd
from src.infrastructure.config import settings
from src.presentation.streamlit_app.components.page_header import render_page_header
from src.application.use_cases.predict_academic_risk import PredictAcademicRisk

@st.cache_data
def obtener_metadatos_carreras_materias():
    try:
        clean_path = settings.ACADEMIC_CLEAN_PATH
        if clean_path.exists():
            df = pd.read_csv(clean_path)
            carreras = sorted(df["carrera_alumno"].dropna().unique())
            
            # Crear mapa único de código de materia -> código - nombre de materia
            df_unique = df[["codigo_materia", "materia"]].dropna().drop_duplicates().sort_values("codigo_materia")
            materias_dict = {row["codigo_materia"]: f"{row['codigo_materia']} - {row['materia']}" for _, row in df_unique.iterrows()}
            return carreras, materias_dict
    except Exception:
        pass
    
    fallback_carreras = ["INF", "SIS", "RED", "OTRO"]
    fallback_materias = {
        "INF110": "INF110 - INTRODUCCION A LA INFORMATICA",
        "SIS220": "SIS220 - PROGRAMACION II",
        "ADM100": "ADM100 - ADMINISTRACION",
        "MAT101": "MAT101 - CALCULO I",
        "FIS101": "FIS101 - FISICA I",
        "RED210": "RED210 - TELECOMUNICACIONES I"
    }
    return fallback_carreras, fallback_materias

def obtener_importancia_repitencia_dinamica():
    try:
        from src.infrastructure.repositories.model_repository import ModelRepository
        from src.application.services.model_explanation_service import ModelExplanationService
        repo = ModelRepository()
        pipeline = repo.cargar_modelo_final()
        explanation_service = ModelExplanationService()
        df_grouped = explanation_service.obtener_importancia_variables_agrupada(pipeline)
        repite_row = df_grouped[df_grouped["Variable"] == "repite_materia_binaria"]
        if not repite_row.empty:
            return float(repite_row["Importancia"].values[0])
    except Exception:
        pass
    return 0.9149 # fallback

def render_custom_alert(alerta: str, titulo: str, mensaje: str):
    if alerta == "Alto":
        clase = "alert-alto"
        icono = '<i class="bi bi-exclamation-triangle-fill" style="font-size: 1.3rem; vertical-align: middle;"></i>'
    elif alerta == "Medio":
        clase = "alert-medio"
        icono = '<i class="bi bi-exclamation-circle-fill" style="font-size: 1.3rem; vertical-align: middle;"></i>'
    else:
        clase = "alert-bajo"
        icono = '<i class="bi bi-check-circle-fill" style="font-size: 1.3rem; vertical-align: middle;"></i>'
        
    st.markdown(f"""
    <div class="alert-card {clase}">
        <div class="alert-title" style="display: flex; align-items: center; gap: 8px;">
            {icono}
            <span>{titulo}</span>
        </div>
        <div class="alert-body" style="margin-top: 8px;">{mensaje}</div>
    </div>
    """, unsafe_allow_html=True)

def render_custom_rec(rec: str):
    st.markdown(f"""
    <div class="rec-box" style="display: flex; align-items: flex-start; gap: 10px; padding: 15px; border-radius: 8px; border: 1px solid #e2e8f0; background: #ffffff; margin-top: 10px;">
        <i class="bi bi-pin-angle-fill" style="color: #3b82f6; font-size: 1.1rem; margin-top: 2px;"></i>
        <div style="font-size: 14.5px; color: #334155; line-height: 1.5;">{rec}</div>
    </div>
    """, unsafe_allow_html=True)

def render_prediction_view():
    # Inyectar estilos personalizados para una estética premium (tarjetas, alertas y métricas)
    st.markdown("""
        <style>
        .metric-card {
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            border: 1px solid #dee2e6;
            text-align: center;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .metric-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08);
        }
        .metric-value {
            font-size: 32px;
            font-weight: 700;
            margin: 5px 0;
        }
        .metric-label {
            font-size: 13px;
            color: #6c757d;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-weight: 600;
        }
        
        .alert-card {
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            margin-bottom: 25px;
            transition: transform 0.2s ease;
        }
        .alert-card:hover {
            transform: translateY(-2px);
        }
        .alert-title {
            font-size: 20px;
            font-weight: 700;
            margin: 0;
        }
        .alert-body {
            font-size: 15px;
            line-height: 1.6;
            margin: 0;
        }
        
        .alert-alto {
            background: linear-gradient(135deg, #fff5f5 0%, #ffe3e3 100%);
            border-left: 6px solid #d90429;
            color: #850614;
            border-top: 1px solid #ffc9c9;
            border-right: 1px solid #ffc9c9;
            border-bottom: 1px solid #ffc9c9;
        }
        .alert-medio {
            background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
            border-left: 6px solid #d97706;
            color: #78350f;
            border-top: 1px solid #fde68a;
            border-right: 1px solid #fde68a;
            border-bottom: 1px solid #fde68a;
        }
        .alert-bajo {
            background: linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%);
            border-left: 6px solid #16a34a;
            color: #14532d;
            border-top: 1px solid #bbf7d0;
            border-right: 1px solid #bbf7d0;
            border-bottom: 1px solid #bbf7d0;
        }
        </style>
    """, unsafe_allow_html=True)

    render_page_header(
        titulo="Estimación Individual de Riesgo Académico",
        subtitulo="Simulador predictivo basado en modelos históricos para evaluar el riesgo de reprobación a nivel estudiante-materia.",
        icon_class="bi-cpu-fill"
    )
    
    st.markdown(r"""
    <div style='background-color: #EBF8FF; border-radius: 8px; padding: 18px; border-left: 5px solid #3182CE; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
        <div style='color: #2B6CB0; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
            <i class="bi bi-info-circle-fill" style="font-size: 1.1rem;"></i>
            <span>Carácter del Módulo</span>
        </div>
        <p style='margin: 0; font-size: 13.5px; color: #2D3748; line-height: 1.5;'>
            Esta pantalla funciona como un <strong>estimador o simulador individual</strong> y tiene un propósito meramente <strong>orientativo</strong>. 
            Las estimaciones se calculan empleando un modelo entrenado con datos históricos académicos. 
            <strong>No existe una conexión en vivo ni integración en tiempo real</strong> con bases de datos o sistemas de calificaciones institucionales. 
            La unidad de análisis sobre la cual se computa el riesgo es el <strong>registro estudiante-materia</strong> (la cursada de un estudiante en una asignatura específica).
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <h3 style='color: #1e3a8a; font-size: 1.3rem; margin-top: 15px; margin-bottom: 15px; display: flex; align-items: center; gap: 8px;'>
        <i class="bi bi-sliders" style="color: #3b82f6;"></i>
        <span>Configuración del Modelo de Simulación</span>
    </h3>
    """, unsafe_allow_html=True)
    tipo_modelo = st.radio(
        "Seleccione el modelo de predicción a utilizar:",
        options=["base", "alt"],
        format_func=lambda x: "Modelo Base Histórico (Con Repitencia)" if x == "base" else "Modelo Alternativo Complementario (Sin Repitencia)",
        horizontal=True
    )
    
    if tipo_modelo == "base":
        imp_repite = obtener_importancia_repitencia_dinamica()
        st.markdown(f"""
        <div style='background-color: #FFF9E6; border-radius: 8px; padding: 18px; border-left: 5px solid #FFC107; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
            <div style='color: #856404; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
                <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.1rem;"></i>
                <span>Advertencia de Dominancia</span>
            </div>
            <p style='margin: 0; font-size: 13.5px; color: #664d03; line-height: 1.5;'>
                El modelo base histórico incluye la variable de repitencia previa (<code>repite_materia_binaria</code>), 
                la cual posee un <strong>{imp_repite:.2%}</strong> del peso explicativo total en el árbol. Esto se debe a que en el dataset histórico de modelamiento, 
                los alumnos en primera cursada registraron un 100% de aprobación. Para simulaciones de estudiantes regulares sin repitencias 
                que deseen evaluar su vulnerabilidad según su avance general (PPA, PPAC), se recomienda emplear el <strong>Modelo Alternativo</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style='background-color: #EBF8FF; border-radius: 8px; padding: 18px; border-left: 5px solid #3182CE; margin-bottom: 25px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);'>
            <div style='color: #2B6CB0; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px; font-size: 15px;'>
                <i class="bi bi-info-circle-fill" style="font-size: 1.1rem;"></i>
                <span>Modelo Alternativo</span>
            </div>
            <p style='margin: 0; font-size: 13.5px; color: #2D3748; line-height: 1.5;'>
                Este modelo ha sido entrenado excluyendo la variable de repitencia. Su recall general es menor, 
                pero basa su predicción en el promedio acumulado (PPA), promedio de avance (PPAC) y el nivel de la materia, evitando el sesgo dominante de repitencia.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    carreras, materias_dict = obtener_metadatos_carreras_materias()
    
    col_input, col_result = st.columns([1, 1.2], gap="large")
    
    with col_input:
        st.subheader("Datos de la Simulación")
        
        with st.form("predictor_form"):
            carrera = st.selectbox("Carrera del Alumno", options=carreras, index=0)
            
            materia_options = list(materias_dict.keys())
            materia_sel = st.selectbox(
                "Código y Nombre de la Materia", 
                options=materia_options, 
                format_func=lambda x: materias_dict[x],
                index=0
            )
            
            nivel = st.slider("Nivel de la Materia (Semestre)", min_value=1, max_value=9, value=3)
            
            repite = st.radio(
                "¿Está repitiendo la materia?", 
                options=[0, 1], 
                format_func=lambda x: "Sí (Repitiendo)" if x == 1 else "No (Primera vez)", 
                index=0,
                help="Nota: Si seleccionó el modelo alternativo sin repitencia, este dato no afectará la predicción."
            )
            
            ppa = st.number_input(
                "PPA (Promedio Ponderado Acumulado)", 
                min_value=0.0, 
                max_value=100.0, 
                value=70.0, 
                step=0.5,
                help="Rango válido: 0 a 100"
            )
            
            ppac = st.number_input(
                "PPAC (Promedio de Avance Académico)", 
                min_value=0.0, 
                max_value=100.0, 
                value=68.5, 
                step=0.5,
                help="Rango válido: 0 a 100"
            )
            
            submit_btn = st.form_submit_button("Estimar Riesgo Académico", width="stretch")
            
    with col_result:
        st.subheader("Resultado de la Estimación")
        
        if submit_btn:
            try:
                predictor = PredictAcademicRisk()
                res = predictor.ejecutar(
                    carrera_alumno=carrera,
                    codigo_materia=materia_sel,
                    nivel_materia=nivel,
                    repite_materia_binaria=repite,
                    ppa=ppa,
                    ppac=ppac,
                    usar_alternativo=(tipo_modelo == "alt")
                )
                
                pred = res["prediccion"]
                etiqueta = res["etiqueta"]
                prob = res["probabilidad_riesgo"]
                alerta = res["alerta"]
                interpretacion = res["interpretacion"]
                recs = res["recomendaciones"]
                modelo_usado = res["modelo_utilizado"]
                
                # Renderizar alerta personalizada premium
                render_custom_alert(
                    alerta=alerta,
                    titulo=f"{etiqueta} (Alerta {alerta})",
                    mensaje=interpretacion
                )
                
                st.write("")
                col_m1, col_m2 = st.columns(2)
                with col_m1:
                    color_alerta = '#d90429' if alerta == 'Alto' else '#d97706' if alerta == 'Medio' else '#16a34a'
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Probabilidad de Riesgo</div>
                        <div class="metric-value" style="color: {color_alerta};">{prob:.2%}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with col_m2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Nivel de Alerta</div>
                        <div class="metric-value" style="color: {color_alerta};">{alerta}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.write("")
                st.progress(prob)
                
                st.markdown(r"""
                <p style='font-size: 11.5px; color: #64748b; line-height: 1.4; margin-top: 10px; margin-bottom: 5px;'>
                    <i class="bi bi-info-circle-fill"></i> <em>Nota sobre los Niveles</em>: Los niveles de alerta (Bajo, Medio, Alto) se calculan como rangos a partir de la probabilidad 
                    estimada por el modelo de clasificación binaria (Target original: reprobado/aprobado) y no corresponden a clases originales del dataset.
                </p>
                """, unsafe_allow_html=True)
                
                # Mostrar el modelo actual utilizado
                st.markdown(f"""
                <p style='font-size: 11.5px; color: #475569; font-weight: 600; margin-bottom: 15px;'>
                    <i class="bi bi-cpu" style="color: #3b82f6;"></i> Modelo Utilizado: {modelo_usado}
                </p>
                """, unsafe_allow_html=True)
                
                st.write("")
                st.markdown("""
                <h4 style='color: #1e3a8a; font-size: 1.15rem; margin-top: 10px; margin-bottom: 10px; display: flex; align-items: center; gap: 8px;'>
                    <i class="bi bi-clipboard2-check-fill" style="color: #3b82f6;"></i>
                    <span>Recomendaciones Académicas de Intervención</span>
                </h4>
                """, unsafe_allow_html=True)
                for r in recs:
                    render_custom_rec(r)
                    
            except Exception as e:
                st.error(f"Error al calcular la predicción: {e}")
                st.info("Asegúrese de haber entrenado los modelos previamente desde la pestaña de 'Entrenamiento'.")
        else:
            st.markdown(r"""
            <div style='background-color: #EBF8FF; border-radius: 8px; padding: 18px; border-left: 5px solid #3182CE;'>
                <p style='margin: 0; font-size: 14px; color: #2D3748; display: flex; align-items: center; gap: 8px;'>
                    <i class="bi bi-info-circle-fill"></i>
                    <span>Complete el formulario a la izquierda y haga clic en <strong>Estimar Riesgo Académico</strong>.</span>
                </p>
            </div>
            """, unsafe_allow_html=True)

