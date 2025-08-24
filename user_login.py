import streamlit as st

st.title("Session State Demo")


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    if st.button("Login"):
        st.session_state.logged_in =True
        st.success("You are now logged In")

else:
    st.write("Welcome Back")
    if st.button("Logout"):
        st.session_state.logged_in = False
print("Script Executed")