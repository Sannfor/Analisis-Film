# Sentiment Analysis App

A simple Streamlit app for sentiment analysis of movie reviews.

## About

This project loads a pre-trained sentiment analysis model and a vectorizer to predict whether a movie review is positive or negative.

## Files

- `app.py` - Streamlit application entry point.
- `sentiment_model.pkl` - Saved trained sentiment model.
- `vectorizer.pkl` - Saved text vectorizer used to transform input reviews.

## Dataset

- Download the dataset from: [IMDB Dataset of 50K Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)

## Requirements

- Python 3.8+
- Streamlit
- scikit-learn
- joblib

## Install

```bash
pip install streamlit scikit-learn joblib
```

## Run

```bash
streamlit run app.py
```

## Usage

1. Open the Streamlit app in your browser.
2. Enter a movie review in the text area.
3. Click the `Analisis Sentimen` button.
4. The app will display whether the sentiment is positive or negative.

## Notes

- Make sure `sentiment_model.pkl` and `vectorizer.pkl` are present in the project directory.
- This application assumes the model predicts labels `positive` and `negative`.
- The dataset is not stored in the repository; download it from the link above if needed.
