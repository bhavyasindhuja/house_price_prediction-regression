from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {
        "LotArea": float(request.form["LotArea"]),
        "BedroomAbvGr": int(request.form["BedroomAbvGr"]),
        "BathroomAbvGr": int(request.form["BathroomAbvGr"]),
        "YearBuilt": int(request.form["YearBuilt"]),
        "YearRemodAdd": int(request.form["YearRemodAdd"]),
        "GrLivArea": float(request.form["GrLivArea"]),
        "GarageCars": int(request.form["GarageCars"]),
        "GarageArea": float(request.form["GarageArea"])
    }

    # 🔥 Call FastAPI backend
    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    result = response.json()

    return render_template(
        "index.html",
        prediction_text=f"Estimated House Price: ₹ {result['price_lakhs']} Lakhs"
    )


if __name__ == "__main__":
    app.run(debug=True)