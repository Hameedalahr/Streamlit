import streamlit as st


st.title("Session State Demo")

if "counter" not in st.session_state:

    st.session_state.counter=0


if st.button("Increment"):
    st.session_state.counter+=1

st.write("Counter Value: ",st.session_state.counter)

if "name" not in st.session_state:
    st.session_state.name = "Guest"

name_input = st.text_input("Enter the name",st.session_state.name)

if name_input != st.session_state.name:
    st.session_state.name = name_input

st.write("Hello,",st.session_state.name)

print("Script Executed")