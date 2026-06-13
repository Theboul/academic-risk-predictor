import streamlit as st
import pandas as pd

def render_dataframe(df: pd.DataFrame, use_container_width: bool = True):
    width_val = "stretch" if use_container_width else "content"
    st.dataframe(df, width=width_val)

