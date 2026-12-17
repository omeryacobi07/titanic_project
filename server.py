from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load("model.pkl")


@app.get("/")
def home():
    return {"message": "Titanic survival prediction API. Use /predict?pclass=1&sex=female&age=25&fare=100"}


@app.get("/predict")
def predict(pclass: int, sex: str, age: float, fare: float):
    s = 1 if sex == "female" else 0
    person = pd.DataFrame([[pclass, s, age, fare]], columns=["Pclass", "Sex", "Age", "Fare"])
    result = model.predict(person)[0]
    return {"prediction": "Survived" if result == 1 else "Died"}
