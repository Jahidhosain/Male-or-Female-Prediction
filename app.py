from flask import Flask, render_template, request
import pickle
import numpy as np

# ==========================
# LOAD MODEL
# ==========================

model = pickle.load(open("model.pkl", "rb"))

# ==========================
# CREATE FLASK APP
# ==========================

app = Flask(__name__)

# ==========================
# HOME PAGE
# ==========================

@app.route("/")
def home():
    return render_template("index.html")

# ==========================
# PREDICTION
# ==========================

@app.route("/predict", methods=["POST"])
def predict():

    # Get input from HTML
    height = float(request.form["height"])
    weight = float(request.form["weight"])

    # Convert into numpy array
    data = np.array([[height, weight]])

    # Prediction
    prediction = model.predict(data)

    # Output
    if prediction[0] == 1:
        result = "Male"
    else:
        result = "Female"

    return render_template(
        "index.html",
        prediction=result
    )

# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":
    app.run(debug=True)