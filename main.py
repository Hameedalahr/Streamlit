import streamlit as st
import pandas as pd


st.markdown("""
<style>
    .st-emotion-cache-cqw0tj.el4r43z15
    {
        visibility:hidden;
    }             
</style>
""",unsafe_allow_html=True)

table = pd.DataFrame({"Column1":[1,2,3,4,5,6],"Column2":[3,4,5,6,8,7],"Column3":[8,2,7,1,4,6]})
st.title("Hi, I am Streamlit Web APP")
st.subheader("I am a subheader")
st.header("I am a header")
st.text("lorem epsum")
st.markdown("**Hello** World")
st.markdown("*Hello* World")
st.markdown("[Google](www.google.com)")
st.caption("Hi,I am a Caption")
json = {"a":"1,2,4","b":"2,3,4","c":"4,6,7"}
st.json(json)

code = """
print("Hello world")
def func():
    return 0
"""

st.code(code)

st.metric(label="Wind Speed",value="120ms⁻¹",delta = "-1.4ms⁻¹")
st.table(table)
st.dataframe(table)
st.image("ChatGPT Image Aug 2, 2025, 10_37_02 AM.png",caption="rohith image")
st.audio("Power House.mp3")
st.video("stox bazaar 2.mp4")

state=st.checkbox("Checkbox")
if state:
    st.write('hi')
else:
    pass