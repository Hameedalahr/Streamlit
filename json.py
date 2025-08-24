import streamlit as st
import pandas as pd

person = {
    "Name" : "Hameed",
    "Age" : 25,
    "Skills" : ["Python","Streamlit","Machine Learning"]
}


st.json(person)
st.write("Dictionary displayed with `st.write`:",person)