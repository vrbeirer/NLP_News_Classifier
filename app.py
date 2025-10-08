from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Load model and vectorizer from model/ folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, "model", "bbc_classifier.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "model", "tfidf.pkl"))

# Preprocessing function
def preprocess(text):
    return text  # Replace with actual cleaning logic if needed

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        user_input = request.form["news"]
        processed = preprocess(user_input)
        vectorized = vectorizer.transform([processed])
        prediction = model.predict(vectorized)[0]
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
