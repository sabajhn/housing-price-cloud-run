import pickle
from pathlib import Path
from typing import List

import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

MODEL_PATH = Path("model.pkl")

app = FastAPI(
    title="California Housing Price Prediction API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


@app.get("/")
def read_root():
    return {
        "message": "California Housing Price Prediction API is running.",
        "docs": "/docs",
        "predict_endpoint": "/predict/",
    }


class HouseFeatures(BaseModel):
    longitude: float = Field(..., example=-122.23)
    latitude: float = Field(..., example=37.88)
    housing_median_age: float = Field(..., example=41.0)
    total_rooms: float = Field(..., example=880.0)
    total_bedrooms: float | None = Field(None, example=129.0)
    population: float = Field(..., example=322.0)
    households: float = Field(..., example=126.0)
    median_income: float = Field(..., example=8.3252)
    ocean_proximity: str = Field(..., example="NEAR BAY")


@app.post("/predict/")
def predict(houses: List[HouseFeatures]):
    X = pd.DataFrame([house.model_dump() for house in houses])
    predictions = model.predict(X)

    return [
        {
            "predicted_median_house_value": round(float(prediction), 2),
            "unit": "USD",
        }
        for prediction in predictions
    ]
