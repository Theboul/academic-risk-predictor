import streamlit as st

def render_alert_risk(etiqueta: str, msg: str):
    st.markdown(f"""
    <div style='background-color: #FFFFFF; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); border-left: 5px solid #E76F51; margin-bottom: 20px;'>
        <h3 style='color: #E76F51; margin: 0;'>⚠️ {etiqueta}</h3>
        <p style='margin: 5px 0 0 0; font-size: 14px; color: #555;'>{msg}</p>
    </div>
    """, unsafe_allow_html=True)

def render_alert_safe(etiqueta: str, msg: str):
    st.markdown(f"""
    <div style='background-color: #FFFFFF; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); border-left: 5px solid #2A9D8F; margin-bottom: 20px;'>
        <h3 style='color: #2A9D8F; margin: 0;'>✅ {etiqueta}</h3>
        <p style='margin: 5px 0 0 0; font-size: 14px; color: #555;'>{msg}</p>
    </div>
    """, unsafe_allow_html=True)

def render_recommendation_box(rec: str):
    st.markdown(f"""
    <div style='background-color: #F8F9FA; border-radius: 6px; padding: 15px; margin-top: 10px; border: 1px solid #E9ECEF;'>
        📌 {rec}
    </div>
    """, unsafe_allow_html=True)
