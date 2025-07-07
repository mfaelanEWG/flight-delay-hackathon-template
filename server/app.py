# server/app.py

"""
API server for flight delay predictions and airport list.
- /predict: POST endpoint to get delay probability for a given day and airport.
- /airports: GET endpoint to get sorted list of airport names and IDs.
All responses are JSON.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

# Get the absolute path to the directory containing this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, '../data/model.pkl')
AIRPORTS_PATH = os.path.join(BASE_DIR, '../data/airports.csv')

# Load model and airport data
model = pickle.load(open(MODEL_PATH, 'rb'))
airports = pd.read_csv(AIRPORTS_PATH).sort_values('AirportName')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    day = data.get('day_of_week')
    airport_id = data.get('airport_id')
    if day is None or airport_id is None:
        return jsonify({'error': 'Missing day_of_week or airport_id'}), 400
    proba = model.predict_proba([[day, airport_id]])[0]
    return jsonify({
        'probability_not_delayed': proba[0],
        'probability_delayed': proba[1],
        'confidence_percent': round(max(proba) * 100, 2)
    })

@app.route('/airports', methods=['GET'])
def get_airports():
    return jsonify(airports.to_dict(orient='records'))

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'message': 'Flight Delay Prediction API',
        'endpoints': ['/predict (POST)', '/airports (GET)']
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)