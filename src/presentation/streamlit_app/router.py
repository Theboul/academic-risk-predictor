import streamlit as st
from src.presentation.streamlit_app.views.home_view import render_home_view
from src.presentation.streamlit_app.views.academic_data_view import render_academic_data_view
from src.presentation.streamlit_app.views.survey_analysis_view import render_survey_analysis_view
from src.presentation.streamlit_app.views.model_training_view import render_model_training_view
from src.presentation.streamlit_app.views.model_evaluation_view import render_model_evaluation_view
from src.presentation.streamlit_app.views.prediction_view import render_prediction_view
from src.presentation.streamlit_app.views.reports_view import render_reports_view
from src.presentation.streamlit_app.views.methodology_view import render_methodology_view

def route_page(page_key: str):
    """
    Rutea la aplicación Streamlit hacia la vista seleccionada.
    """
    if page_key == "home":
        render_home_view()
    elif page_key == "academic_data":
        render_academic_data_view()
    elif page_key == "survey_analysis":
        render_survey_analysis_view()
    elif page_key == "model_training":
        render_model_training_view()
    elif page_key == "model_evaluation":
        render_model_evaluation_view()
    elif page_key == "prediction":
        render_prediction_view()
    elif page_key == "reports":
        render_reports_view()
    elif page_key == "methodology":
        render_methodology_view()
    else:
        render_home_view()
