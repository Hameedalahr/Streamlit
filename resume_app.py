import streamlit as st
import pandas as pd

st.sidebar.title('Navigation')

section = st.sidebar.radio("Go to",["About","Skills","Experience","Education","Contact"])

skills = {
    'Python'  :0.8,
    'Machine Learning' : 0.8,
    'Streamlit':0.9,
    'SQL':0.7,
    'Data visulization':0.8
}

st.title("Hameed")
st.subheader("Data Scientist")

if section =='About' : 
    st.markdown(f"""
    Currently Pursuing in Data science and also interning at LPDG India
    """)

elif section =="Skills":
    st.header("Skills overview")
    for skill,level in skills.items():
        st.write(f"{skill}")
        st.progress(level)

    df_skills = pd.DataFrame({
        "Skill": list(skills.keys()),
        "proficiency": list(skills.values())
    })

    st.bar_chart(df_skills.set_index("Skill"))
elif section=="Experience":
    st.header("Work Experience")

    with st.expander(f"Data Science Intern | LPDG India | August 2025"):
        st.write(f"""
        - Working on Data preprocessing under realtime projects
        - In additional,Learning New tools and Implementing it.
        """)

    with st.expander(f"Video Editor | Genie Finance | May 2024"):
        st.write(f"""
        - Worked as a Video editor for a social Media Handle named "Genie Finance"
        - Generated Leads for their own bussiness with my interactive presentation
        """)

elif section == "Education":
    st.header("Education")

    st.write("B.Tech In Computer Science & Engineering (Data Science) of RGM College of Engineering and Technology")

elif section == "Contact":

    st.header("Get in touch")
    col1,col2 = st.columns(2)

    with col1:

        email = st.text_input("Email")
        phone = st.text_input("Phone")

    with col2:

        linkedin = st.text_input("LinkedIN URL")
        Discord = st.text_input("Discord Name")

    st.text_area("Message")

    send = st.button("Send")

    if send:
        st.success("Message Sent")
    

print("Script Executed")