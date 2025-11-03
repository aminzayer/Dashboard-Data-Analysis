"""
This module provides functions to display various charts in a Streamlit application.
"""

import streamlit as st
import pandas as pd
import numpy as np

def display_line_chart(data):
    """
    Displays a line chart.

    Args:
        data (pd.DataFrame): A DataFrame containing the data to be plotted.
    """
    st.line_chart(data)
