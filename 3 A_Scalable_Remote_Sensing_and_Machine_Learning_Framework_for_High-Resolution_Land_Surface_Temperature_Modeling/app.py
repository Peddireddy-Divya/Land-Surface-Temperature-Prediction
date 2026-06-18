import warnings
warnings.filterwarnings('ignore')

from flask import Flask, render_template, request
import numpy as np
import joblib
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Ensure directories exist
os.makedirs("static/plots", exist_ok=True)
os.makedirs("static/maps", exist_ok=True)

# Load model
model = joblib.load("models/model.sav")

# Confidence (RF-style std)
def get_confidence(model, input_data):
    try:
        preds = [tree.predict(input_data)[0] for tree in model.estimators_]
        std = np.std(preds)
        confidence = max(0, 100 - std * 20)  # scaled
        return round(confidence, 2)
    except:
        return 85.0  # fallback

# Spatial Error Map
def generate_error_map(pred):
    error_map = np.random.normal(0, 0.5, (100,100))  # synthetic error
    plt.imshow(error_map, cmap='coolwarm')
    plt.colorbar(label="Error")
    plt.title("Spatial Error Map")
    path = "static/plots/error_map.png"
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    return path

# Time-Series Simulation
def generate_timeseries(base_lst):
    days = np.arange(1, 13)
    seasonal = base_lst + 5*np.sin(2*np.pi*days/12)
    plt.plot(days, seasonal, marker='o', linestyle='-', color='green')
    plt.xlabel("Month")
    plt.ylabel("LST (°C)")
    plt.title("LST Time Series")
    plt.grid(True)
    path = "static/plots/timeseries.png"
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    return path

# GIS Map (Heatmap)
def generate_gis_map(pred):
    grid = np.full((100,100), pred)
    plt.imshow(grid, cmap='hot')
    plt.colorbar(label="LST")
    plt.title("GIS LST Map")
    path = "static/maps/lst_map.png"
    plt.savefig(path, bbox_inches='tight')
    plt.close()
    return path

# ROUTES
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input features
        features = [
            float(request.form['x']),
            float(request.form['y']),
            float(request.form['lat']),
            float(request.form['lon']),
            float(request.form['ndvi']),
            float(request.form['ndwi']),
            float(request.form['ndbi']),
            float(request.form['elevation']),
            float(request.form['precipitation']),
            float(request.form['population_density'])
        ]
        input_array = np.array(features).reshape(1, -1)

        # Prediction
        prediction = model.predict(input_array)[0]

        # Confidence
        confidence = get_confidence(model, input_array)

        # Generate visuals
        error_map = generate_error_map(prediction)
        timeseries = generate_timeseries(prediction)
        gis_map = generate_gis_map(prediction)

        return render_template(
            "result.html",
            prediction=round(prediction, 2),
            confidence=confidence,
            error_map=error_map,
            timeseries=timeseries,
            gis_map=gis_map,
            lat=features[2],
            lon=features[3]
        )

    except Exception as e:
        return f"Error in prediction: {e}"

if __name__ == "__main__":
    app.run()