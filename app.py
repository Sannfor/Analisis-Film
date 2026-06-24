import streamlit as st
import joblib

# Load model dan vectorizer yang sudah disimpan
model = joblib.load('sentiment_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

st.title("Sentiment Analysis App")
st.write("Masukkan ulasan film di bawah ini untuk melihat apakah itu positif atau negatif.")

# Input teks dari user
user_input = st.text_area("Tulis ulasanmu di sini:")

if st.button("Analisis Sentimen"):
    if user_input:
        # Transformasi input ke bentuk angka
        data = vectorizer.transform([user_input])
        # Prediksi
        prediction = model.predict(data)
        
        # Tampilkan hasil
        if prediction[0] == 'positive':
            st.success("Sentimen: POSITIF")
        else:
            st.error("Sentimen: NEGATIF")
    else:
        st.warning("Tolong masukkan teks terlebih dahulu.")