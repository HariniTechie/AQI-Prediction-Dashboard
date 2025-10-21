from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model
model = joblib.load("aqi_model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        features = np.array([[
            float(data['pm25']),
            float(data['pm10']),
            float(data['no2']),
            float(data['co']),
            float(data['so2']),
            float(data['o3'])
        ]])
        prediction = model.predict(features)[0]
        return jsonify({'aqi': round(prediction, 2)})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == "__main__":
    app.run(debug=True)
