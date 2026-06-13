import streamlit as st

def render_metricas_clasificacion(accuracy: float, precision: float, recall: float, f1: float):
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Recall (Sensibilidad)", f"{recall:.2%}")
    with col2:
        st.metric("F1-Score", f"{f1:.2%}")
    with col3:
        st.metric("Precision (Precisión)", f"{precision:.2%}")
    with col4:
        st.metric("Accuracy Global", f"{accuracy:.2%}")
