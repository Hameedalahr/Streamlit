import streamlit as st
import pandas as pd
import json

st.title("File Upload and Preview")

upload_file = st.file_uploader("Upload a CSV, Excel, or JSON file",type=['csv','xlsx','json'])

if upload_file:

    if upload_file.name.endswith(".csv"):

        df=pd.read_csv(upload_file)
        st.write("CSV Preview")
        st.dataframe(df.head())

    elif upload_file.name.endswith(".xlsx"):

        df=pd.read_excel(upload_file)
        st.write("EXCEL Preview")
        st.dataframe(df.head())

    elif upload_file.name.endswith(".json"):

        data = json.load(upload_file)
        st.write("Json Preview")
        st.json(data)

if upload_file:
    file_size = upload_file.size/1024
    st.write(f"File Name:{upload_file.name},size:{file_size:.2f} KB")

    if file_size>200:
        st.warning("File is large preview may be limited")

