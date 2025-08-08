from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

# ✅ Path to your trained model
model_path = r"D:\demo_irir\demo_iris.pkl"

# ✅ Try loading the model safely
try:
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at: {model_path}")
    
    ml = joblib.load(model_path)
except PermissionError:
    raise HTTPException(status_code=500, detail="Permission denied while loading the model file.")
except Exception as e:
    raise HTTPException(status_code=500, detail=f"Error loading model: {str(e)}")

# ✅ Class labels for iris species
spec_cls = ["setosa", "versicolor", "virginica"]

# ✅ Define input model using Pydantic
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# ✅ Create FastAPI instance
app = FastAPI()

# ✅ Root endpoint
@app.get("/")
def read_root():
    return {"message": "🌸 Welcome to the Iris flower species prediction API!"}

# ✅ Prediction endpoint
@app.post("/predict")
def predict_species(data: IrisInput):
    try:
        features = np.array([[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]])
        prediction = ml.predict(features)
        species = spec_cls[int(prediction[0])]
        return {"Predicted_Species": species}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")
