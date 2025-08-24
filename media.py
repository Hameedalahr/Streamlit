import streamlit as st
import pandas as pd
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

img = Image.new('RGB',(200,100),color='skyblue')

st.image(img,caption='simple Image',use_container_width=True)

print("Script executed")


data = pd.DataFrame(np.random.randn(20,3),columns=['a','b','c'])

st.line_chart(data)

audio_file = open('D:\Data Science\Streamlit\Power House.mp3',"rb") 
video_file = open('stox bazaar 2.mp4',"rb") 

st.video("https://youtu.be/gim5p_kpKaM?si=0anl8dHAoQ5WVmgs")

if audio_file:
    st.audio(audio_file.read(),format='audio/mp3')

if video_file:
    st.video(video_file.read())