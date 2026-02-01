import pickle
from flask import Flask, request, render_template
import numpy as np

app = Flask(__name__)

ridge_model = pickle.load(
    open(r"C:\Users\kundu\OneDrive\Desktop\Algerian Forest fire\models\ridge.pkl", "rb")
)

standard_scaler = pickle.load(
    open(r"C:\Users\kundu\OneDrive\Desktop\Algerian Forest fire\models\scaler.pkl", "rb")
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predictdata', methods=['POST'])
def predict_datapoint():

    Temperature = float(request.form['Temperature'])
    RH = float(request.form['RH'])
    Ws = float(request.form['Ws'])
    Rain = float(request.form['Rain'])
    FFMC = float(request.form['FFMC'])
    DMC = float(request.form['DMC'])
    ISI = float(request.form['ISI'])
    Classes = float(request.form['Classes'])
    Region = float(request.form['Region'])

    new_data_scaled = standard_scaler.transform(
        [[Temperature, RH, Ws, Rain, FFMC, DMC, ISI,  Classes, Region]]
    )

    result = ridge_model.predict(new_data_scaled)[0]

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
