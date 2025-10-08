# 📰 BBC News Classification App

A Flask-based web application that classifies BBC news articles into different categories using a Machine Learning model trained on the **BBC News dataset**.

---

## 🚀 Project Overview

This project demonstrates text classification using Natural Language Processing (NLP).  
It uses a trained **TF-IDF Vectorizer** and a **Machine Learning model** to predict the category of a news article entered by the user.

The categories include:
- Business  
- Entertainment  
- Politics  
- Sport  
- Tech  

---

## 🧠 Tech Stack

- **Python 3**
- **Flask** – for building the web interface
- **scikit-learn** – for training and saving the model
- **joblib** – for model serialization
- **HTML/CSS** – for the frontend interface
- **Pandas / NumPy** – for data handling (used in training)

---

## 📂 Project Structure

NLP_News_Classifier
│
├── app.py # Main Flask app
├── model/
│ ├── bbc_classifier.pkl # Trained classification model
│ └── tfidf.pkl # TF-IDF vectorizer
├── templates/
│ └── index.html # Frontend template
├── bbc-news-data.csv # Dataset used for training
├── BBC News Classificati.ipynb # Jupyter notebook for model training
├── README.md # Project documentation
└── requirements.txt # List of dependencies

---

## Create and activate a virtual environment

python -m venv venv
venv\Scripts\activate   # For Windows
source venv/bin/activate  # For macOS/Linux


## Install dependencies

pip install -r requirements.txt


## Run the flask app

python app.py


## open your browser and visit

http://127.0.0.1:5000/
