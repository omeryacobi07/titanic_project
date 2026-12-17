Titanic Survival Prediction

Install:
pip install pandas scikit-learn matplotlib joblib fastapi uvicorn

Run:
python get_data.py      (download data -> titanic.csv)
python train.py         (train model, accuracy, chart, test new data -> model.pkl, chart.png)
python test_model.py    (load saved model.pkl and test it on new passengers)
uvicorn server:app --reload

Endpoints:
http://127.0.0.1:8000/
http://127.0.0.1:8000/predict?pclass=1&sex=female&age=25&fare=100

Documentation: project_document.docx
