import streamlit as st

with st.container():
    st.write("This is inside a container")

st.divider()

col1,col2 = st.columns(2)

with col1:
    st.write("Column 1 Content")
    st.write("Namaste")

with col2:
    st.write("Column 2 content")
    st.write("Salamaleikum")

with st.expander("More Info"):
    st.write("Hidden Content revealed when expanded")

st.divider()

st.caption("It is caption!")

option = st.sidebar.selectbox("Select page: ", ["Home","Settings","About"])

st.sidebar.write("Sidebar Content here")

st.write("Current page: ",{option})

print("Script Executed")