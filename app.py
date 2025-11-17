import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import json
import requests
from io import BytesIO

st.set_page_config(page_title="Animal Classifier", layout="wide")

st.title("🐾 Animal Classification App")
st.subheader("Team Alpha Unit")
st.write("Satya Prakash | Anjali Kumari | Maika | Prince | Maaz Zama | Rajeev Kumar")
st.write("Mentor: **Dr. Premanand Sahu**")

# -----------------------------------------------------------
#  GOOGLE DRIVE DIRECT DOWNLOAD LINKS  (CORRECTED!)
# -----------------------------------------------------------

MODEL_URL = "https://drive.google.com/uc?export=download&id=16jW26GYlKvxHAcoYHT071SOkY29hILVA"
CLASS_MAP_URL = "https://drive.google.com/uc?export=download&id=1nuRFIghbB5u9D92uYaSGSUWOnRnWcXY2"

# -----------------------------------------------------------
#  LOAD MODEL FROM GOOGLE DRIVE
# -----------------------------------------------------------
@st.cache_resource
def load_model():

    # Download model
    st.info("Downloading model from Google Drive...")
    model_bytes = requests.get(MODEL_URL).content
    model = tf.keras.models.load_model(BytesIO(model_bytes))

    # Download class mapping
    st.info("Loading class labels...")
    json_bytes = requests.get(CLASS_MAP_URL).content
    class_to_idx = json.loads(json_bytes.decode("utf-8"))
    idx_to_class = {v: k for k, v in class_to_idx.items()}

    return model, idx_to_class

model, idx_to_class = load_model()

# -----------------------------------------------------------
#  FILE UPLOAD
# -----------------------------------------------------------
uploaded_file = st.file_uploader("Upload an animal image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    img = Image.open(uploaded_file).convert("RGB")
    st.image(img, caption="Uploaded Image", width=300)

    # Preprocess
    img_resized = img.resize((224, 224))
    x = np.array(img_resized)
    x = tf.keras.applications.efficientnet.preprocess_input(x)
    x = np.expand_dims(x, axis=0)

    # Predict
    pred = model.predict(x)[0]
    class_idx = np.argmax(pred)
    confidence = float(pred[class_idx])

    st.success(f"Prediction: **{idx_to_class[class_idx]}**")
    st.write(f"Confidence: **{confidence:.4f}**")
