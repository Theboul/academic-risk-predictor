import streamlit as st

def render_prediction_form(carreras, materias):
    with st.form("predictor_form"):
        carrera = st.selectbox("Carrera del Alumno", options=carreras, index=0)
        materia = st.selectbox("Código de la Materia", options=materias, index=0)
        nivel = st.slider("Nivel de la Materia (Semestre)", min_value=1, max_value=9, value=3)
        repite = st.radio("¿Está repitiendo la materia?", options=[0, 1], 
                         format_func=lambda x: "Sí (Repitiendo)" if x == 1 else "No (Primera vez)", index=0)
        ppa = st.number_input("PPA (Promedio Ponderado Acumulado)", min_value=0.0, max_value=100.0, value=70.0, step=0.5)
        ppac = st.number_input("PPAC (Promedio de Avance Académico)", min_value=0.0, max_value=100.0, value=68.5, step=0.5)
        
        submit_btn = st.form_submit_button("Estimar Riesgo Académico", width="stretch")
        
    return submit_btn, {
        "carrera_alumno": carrera,
        "codigo_materia": materia,
        "nivel_materia": nivel,
        "repite_materia_binaria": repite,
        "ppa": ppa,
        "ppac": ppac
    }
