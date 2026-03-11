import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("fish_classifier_model_cnn.h5")

classes = ['animal fish','animal fish bass','fish sea_food black_sea_sprat','fish sea_food gilt_head_bream',
           'fish sea_food hourse_mackerel','fish sea_food red_mullet','fish sea_food red_sea_bream','fish sea_food sea_bass','fish sea_food shrimp'
           'fish sea_food striped_red_mullet','fish sea_food trout']

st.title("Fish Image Classifier")

file = st.file_uploader("Upload Fish Image")

if file:

    image = Image.open(file)
    st.image(image)

    img = image.resize((224,224))
    img = np.array(img)/255.0
    img = np.expand_dims(img,axis=0)

    prediction = model.predict(img)

    class_index = np.argmax(prediction)

    st.write("Prediction:", classes[class_index])
    st.write("Confidence:", np.max(prediction))