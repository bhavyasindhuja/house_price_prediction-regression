from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

app = FastAPI()

class HouseData(BaseModel):
    LotArea: float
    BedroomAbvGr: int
    BathroomAbvGr: int
    YearBuilt: int
    YearRemodAdd: int
    GrLivArea: float
    GarageCars: int
    GarageArea: float

@app.get("/")
def home():
    return {"message": "API Running"}

@app.post("/predict")
def predict(data: HouseData):

    input_data = np.array([[ 
        data.LotArea,
        data.BedroomAbvGr,
        data.BathroomAbvGr,
        data.YearBuilt,
        data.YearRemodAdd,
        data.GrLivArea,
        data.GarageCars,
        data.GarageArea
    ]])

    prediction = model.predict(input_data)[0]
    price_lakhs = prediction / 100000

    return {
        "price": float(prediction),
        "price_lakhs": round(price_lakhs, 2)
    }