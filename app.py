import streamlit as st

st.set_page_config(
    page_title="Financial Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Financial Dashboard")
st.markdown("Welcome to your financial dashboard. Select a page from the sidebar to get started.")

st.sidebar.success("Select a page above.")
