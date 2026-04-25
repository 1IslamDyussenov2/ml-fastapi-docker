from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()


model = joblib.load("model.joblib")



@app.get("/")
def home():
    return {"message": "ML API is running"}



@app.post("/predict")
def predict(features: list):
    # превращаем список в numpy массив
    data = np.array(features).reshape(1, -1)

    
    prediction = model.predict(data)

    return {"prediction": int(prediction[0])}