import streamlit as st

def render_alert_risk(etiqueta: str, msg: str):
    st.markdown(f"""
    <div style='background-color: #FFFFFF; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); border-left: 5px solid #E76F51; margin-bottom: 20px;'>
        <h3 style='color: #E76F51; margin: 0; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-exclamation-triangle-fill" style="font-size: 1.25rem;"></i>
            <span>{etiqueta}</span>
        </h3>
        <p style='margin: 8px 0 0 0; font-size: 14px; color: #555; line-height: 1.5;'>{msg}</p>
    </div>
    """, unsafe_allow_html=True)

def render_alert_safe(etiqueta: str, msg: str):
    st.markdown(f"""
    <div style='background-color: #FFFFFF; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); border-left: 5px solid #2A9D8F; margin-bottom: 20px;'>
        <h3 style='color: #2A9D8F; margin: 0; display: flex; align-items: center; gap: 8px;'>
            <i class="bi bi-check-circle-fill" style="font-size: 1.25rem;"></i>
            <span>{etiqueta}</span>
        </h3>
        <p style='margin: 8px 0 0 0; font-size: 14px; color: #555; line-height: 1.5;'>{msg}</p>
    </div>
    """, unsafe_allow_html=True)

def render_recommendation_box(rec: str):
    st.markdown(f"""
    <div style='background-color: #F8F9FA; border-radius: 6px; padding: 15px; margin-top: 10px; border: 1px solid #E9ECEF; display: flex; align-items: flex-start; gap: 10px; font-size: 14.5px; line-height: 1.5; color: #334155;'>
        <i class="bi bi-pin-angle-fill" style="color: #3b82f6; font-size: 1.1rem; margin-top: 2px;"></i>
        <div>{rec}</div>
    </div>
    """, unsafe_allow_html=True)
