"""
Main application for the Semantic Search Sample dashboard.
"""

import streamlit as st
import pandas as pd
import numpy as np
from components.kpi import display_kpi
from components.charts import display_line_chart

# Page configuration
st.set_page_config(
    page_title='Semantic Search Sample',
    page_icon='✅',
    layout='wide'
)

# Header
st.markdown("## KPI First Row")

# KPIs - First Row
kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    display_kpi("First KPI", 111, "red")

with kpi2:
    display_kpi("Second KPI", 222, "red")

with kpi3:
    display_kpi("Third KPI", 333, "red")

st.markdown("<hr/>", unsafe_allow_html=True)

# Header
st.markdown("## KPI Second Row")

# KPIs - Second Row
kpi01, kpi02, kpi03, kpi04, kpi05 = st.columns(5)

with kpi01:
    display_kpi("Another 1st KPI", 111, "yellow")

with kpi02:
    display_kpi("Another 1st KPI", 222, "yellow")

with kpi03:
    display_kpi("Another 1st KPI", 555, "yellow")

with kpi04:
    display_kpi("Another 1st KPI", 333, "yellow")

with kpi05:
    display_kpi("Another 1st KPI", 444, "yellow")

st.markdown("<hr/>", unsafe_allow_html=True)

# Chart section
st.markdown("## Chart Layout")

chart1, chart2 = st.columns(2)

with chart1:
    chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['a', 'b', 'c'])
    display_line_chart(chart_data)

with chart2:
    chart_data = pd.DataFrame(np.random.randn(2000, 3), columns=['a', 'b', 'c'])
    display_line_chart(chart_data)
