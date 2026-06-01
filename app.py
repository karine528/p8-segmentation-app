import streamlit as st
import requests
from PIL import Image
import io

API_URL = "https://p8-segmentation-api-57cb2a1afb56.herokuapp.com/predict"

st.title("Segmentation d'images Cityscapes")

uploaded_file = st.file_uploader(
    "Choisir une image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.subheader("Image originale")
    st.image(image, use_container_width=True)

    if st.button("Segmenter l'image"):

        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type
                )
            }

            with st.spinner("Segmentation en cours..."):
                response = requests.post(API_URL, files=files, timeout=60)

            if response.status_code == 200:
                mask = Image.open(io.BytesIO(response.content))

                st.subheader("Masque prédit")
                st.image(mask, use_container_width=True)
            else:
                st.error(f"Erreur API : {response.status_code}")
                st.code(response.text)

        except Exception as e:
            st.error(f"Erreur : {str(e)}")