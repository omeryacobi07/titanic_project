Titanic Survival Prediction

Install:
pip install pandas scikit-learn matplotlib joblib fastapi uvicorn

Run:
python get_data.py      (download data -> titanic.csv)
python train.py         (train model, accuracy, chart, test new data -> model.pkl, chart.png)
uvicorn server:app --reload

Test in browser:
http://127.0.0.1:8000/predict?pclass=1&sex=female&age=25&fare=100
