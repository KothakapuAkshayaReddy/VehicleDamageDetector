import streamlit as st
import cv2
from ultralytics import YOLO
import numpy as np

st.title("🚗 Car Damage Detection App")
st.write("Upload an image to detect dents and scratches using AI")

model = YOLO("best_car_damage.pt")  # make sure this file is in the same folder

uploaded_file = st.file_uploader("Upload a car image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)

    results = model.predict(image, conf=0.5)
    annotated_image = results[0].plot()

    st.image(annotated_image, channels="BGR", caption="Detected Damage")
