import streamlit as st
import pandas as pd

data = {
    "Name" : ['Alice','Hameed','Harshith'],
    "Age" : [25,43,22],
    "City" : ["England","Nandyal","Nandyal"]
}

df = pd.DataFrame(data)

st.write("### Using `st.write` for DataFrame")
st.write(df)

st.write("### Statistic Table")
st.table(df)

st.write("### Interactive DataFrame")
st.dataframe(df)

editable_df = st.data_editor(df,num_rows="dynamic")
st.write("Updated DataFrame")
st.write(editable_df)