import streamlit as st


st.header("This is a header")
st.subheader("This is a Subheader")
st.title("This is Title")

st.markdown("**Markdown** _is_ supported! [Visit Streamlit](https://streamlit.io)")
st.text("This is a plain text")

st.write("`st.write()` can handle *mixed content*,like **bold**,_italic_ and numbers:",123)
name = st.text_input("Enter yout name")

if st.button("Click Me"):
    st.write("Button clicked")

choice  = st.radio("Choose an option:",["Hameed","Harshith","Nani"])
st.write("You selected ",choice)

agree = st.checkbox("I agree")

genre = st.selectbox("Pick a Genre: ",["Comedy","Horror","Romantic"])
st.write("You favourite genre is: ",genre)

subgenre = st.multiselect("Pick your favourite subgenre: ",["Emotions","Ethics","Soulful"])

age = st.slider("select your age: " ,0,100,25)
st.write("Age:",age)

number = st.number_input("Enter a number:", min_value=0,max_value = 100,value =10)
st.write("Number: ",number)

date=st.date_input("pick a date")
st.write("Selected Date: ",date)

time = st.time_input("Pick a time")
st.write("Selected Time: ",time)

bio = st.text_area("Write a short bio: ")

file_upload = st.file_uploader("Upload a text file",type=["txt"])

if file_upload is not None:
    content = file_upload.read().decode('utf-8')
    st.text_area("File Content",content,height=200)
    
st.write("Bio:",bio)
st.write("Your favourite subgenre are: ", subgenre)
if agree :
    st.write("Thanks for agreeing")
if name : 
    st.write(f"Hello, {name}")
else:
    st.write("Please Type your name above")

print("Script Executed")

st.markdown("## code block example")

st.code("""
#Python Example
def greet(name):
        return f"Hello,{name}!"
print(greet("Streamlit"))        
""",language="python")


st.success("This is a Success")
st.warning("Be Careful, This is a warning")

st.error("This is a error")

st.info("This is information")

st.markdown("> **Tip:** Use feedback messages to guide the user ")