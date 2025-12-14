import streamlit as st 
import torch
from model_helper import predict

st.title("Vehicle Damage Detection")

uploaded_file = st.file_uploader("Upload the file", type = ['jpg','png','jpeg'])

if uploaded_file :
    image_path = "temp.jpg"

    with open(image_path,"wb") as f:
        f.write(uploaded_file.getbuffer())
        st.image(uploaded_file, caption="Uploaded Image", width=500)
        prediction = predict(image_path)
        st.info(f"Predicted Class: {prediction}")



