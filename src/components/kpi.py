"""
This module provides a function to display Key Performance Indicators (KPIs)
in a Streamlit application.
"""

import streamlit as st

def display_kpi(label, number, color):
    """
    Displays a KPI with a label, a number, and a color.

    Args:
        label (str): The label for the KPI.
        number (int or float): The number to display in the KPI.
        color (str): The color of the number.
    """
    st.markdown(f"**{label}**")
    st.markdown(
        f"<h1 style='text-align: center; color: {color};'>{number}</h1>",
        unsafe_allow_html=True
    )
