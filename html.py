import streamlit as st

html_code = """
<div style="background-color: red; padding:10px">
    <h3>Custom HTML Block</h3>
    <p style="color : yellow">
    This is a green text within a div
    </p>
</div>
"""

st.markdown(html_code,unsafe_allow_html = True)