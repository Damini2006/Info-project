import streamlit as st

st.title("🌼Irir Flower Species prediction🪻")
st.sidebar.write("Enter your inputs")


sl=st.sidebar.slider("sepal_length",0.00,10.00)

sw=st.sidebar.slider("Sepal_width",0.00,10.00)

pl=st.sidebar.slider("Petal_length",0.00,10.00)

pw=st.sidebar.slider("petal_length",0.00,10.00)

btn=st.sidebar.button("submit")
import requests

data = {
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}

res = requests.post("http://127.0.0.1:8000", json=data)
print(res.json())

st.write(result["Predicted_species"])

if btn:
    st.write("sepal Length : ",sl)
    st.write("sepal Length : ",sw)
    st.write("petal Length : ",pl)
    st.write("petal Length : ",pw)



