import streamlit as st

def render_info_card(titulo: str, contenido: str, color_borde: str = "#2A9D8F"):
    st.markdown(f"""
    <div style='background-color: #FFFFFF; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); border-left: 5px solid {color_borde}; margin-bottom: 15px;'>
        <h4 style='margin: 0; color: #333333;'>{titulo}</h4>
        <p style='margin: 10px 0 0 0; color: #555555; font-size: 14px;'>{contenido}</p>
    </div>
    """, unsafe_allow_html=True)
