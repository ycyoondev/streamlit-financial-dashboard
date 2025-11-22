import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Market Overview", page_icon="📊")

st.markdown("# Market Overview")
st.sidebar.header("Market Overview")

st.write(
    """This page will display the market overview data."""
)

# Example placeholder data
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.line_chart(chart_data)
