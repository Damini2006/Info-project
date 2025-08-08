import streamlit as st
import pandas as pd
from PIL import Image
data=pd.read_csv("D:\Instagram-datasets.csv")

st.title("Voters Profile")
check=st.checkbox("Click here upload Image ")

if check:
    file=st.sidebar.file_uploader("upload your file here" ,type=['jpg','png','jpeg'])

    if file:
        img=Image.open(file).convert('RGB')
        st.image(img) 

name=st.sidebar.text_input("Enter the name")
Date=st.sidebar.text_input("Enter date of birth")
age=st.sidebar.slider("Enter the age", 0,70)
phone=st.sidebar.text_input("Enter Phone Number")
address=st.sidebar.text_input("Enter your Address")
sub=st.sidebar.button("submit")

if sub:
    st.write(name)
    st.write(Date)
    st.write(age)
    st.write(phone)
    st.write(address)
if age >= 18:
        st.write(" You are eligible to vote!")


    


