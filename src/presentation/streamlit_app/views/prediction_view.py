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

def render_custom_alert(alerta: str, titulo: str, mensaje: str):
    if alerta == "Alto":
        clase = "alert-alto"
        icono = "🔴"
    elif alerta == "Medio":
        clase = "alert-medio"
        icono = "🟡"
    else:
        clase = "alert-bajo"
        icono = "🟢"
        
    st.markdown(f"""
    <div class="alert-card {clase}">
        <div class="alert-title">{icono} {titulo}</div>
        <div class="alert-body">{mensaje}</div>
    </div>
    """, unsafe_allow_html=True)

def render_custom_rec(rec: str):
    st.markdown(f"""
    <div class="rec-box">
        <span style="font-size: 16px;">📌</span>
        <div>{rec}</div>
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
            margin: 0 0 10px 0;
            display: flex;
            align-items: center;
            gap: 8px;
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
        
        .rec-box {
            background-color: #ffffff;
            border-radius: 8px;
            padding: 16px;
            margin-top: 12px;
            border: 1px solid #e9ecef;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.02);
            display: flex;
            align-items: flex-start;
            gap: 10px;
            font-size: 14px;
            line-height: 1.5;
            color: #2d3748;
        }
        .rec-box:hover {
            border-color: #cbd5e0;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.04);
        }
        </style>
    """, unsafe_allow_html=True)

    render_page_header(
        "🔮 Estimación Individual de Riesgo Académico",
        "Simulador predictivo basado en modelos históricos para evaluar el riesgo de reprobación a nivel estudiante-materia."
    )
    
    st.info(
        "💡 **Carácter del Módulo**: Esta pantalla funciona como un **estimador o simulador individual** y tiene un propósito "
        "meramente **orientativo**. Las estimaciones se calculan empleando un modelo entrenado con datos históricos académicos. "
        "**No existe una conexión en vivo ni integración en tiempo real** con bases de datos o sistemas de calificaciones institucionales. "
        "La unidad de análisis sobre la cual se computa el riesgo es el **registro estudiante-materia** (la cursada de un estudiante en una asignatura específica)."
    )
    
    st.markdown("### 🛠️ Configuración del Modelo de Simulación")
    tipo_modelo = st.radio(
        "Seleccione el modelo de predicción a utilizar:",
        options=["base", "alt"],
        format_func=lambda x: "Modelo Base Histórico (Con Repitencia)" if x == "base" else "Modelo Alternativo Complementario (Sin Repitencia)",
        horizontal=True
    )
    
    if tipo_modelo == "base":
        st.warning(
            "⚠️ **Advertencia de Dominancia**: El modelo base histórico incluye la variable de repitencia previa (`repite_materia_binaria`), "
            "la cual posee un **91.49%** del peso explicativo total en el árbol. Esto se debe a que en el dataset histórico de modelamiento, "
            "los alumnos en primera cursada registraron un 100% de aprobación. Para simulaciones de estudiantes regulares sin repitencias "
            "que deseen evaluar su vulnerabilidad según su avance general (PPA, PPAC), se recomienda emplear el **Modelo Alternativo**."
        )
    else:
        st.info(
            "ℹ️ **Modelo Alternativo**: Este modelo ha sido entrenado excluyendo la variable de repitencia. Su recall general es menor, "
            "pero basa su predicción en el promedio acumulado (PPA), promedio de avance (PPAC) y el nivel de la materia, evitando el sesgo dominante de repitencia."
        )
        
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
                
                # Mostrar el modelo actual utilizado
                st.caption(f"🤖 **Modelo Utilizado**: {modelo_usado}")
                
                st.write("")
                st.markdown("#### 📋 Recomendaciones Académicas de Intervención:")
                for r in recs:
                    render_custom_rec(r)
                    
            except Exception as e:
                st.error(f"Error al calcular la predicción: {e}")
                st.info("Asegúrese de haber entrenado los modelos previamente desde la pestaña de 'Entrenamiento'.")
        else:
            st.info("Complete el formulario a la izquierda y haga clic en **Estimar Riesgo Académico**.")

