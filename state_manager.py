import streamlit as st

def initialize():

    if "order_id" not in st.session_state:
        st.session_state.order_id = None

    if "issue" not in st.session_state:
        st.session_state.issue = None