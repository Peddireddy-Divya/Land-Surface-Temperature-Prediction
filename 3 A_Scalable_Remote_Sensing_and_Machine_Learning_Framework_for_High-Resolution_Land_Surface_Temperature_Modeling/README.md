# High-Resolution Land Surface Temperature Prediction

## Overview

High-Resolution Land Surface Temperature Prediction is a machine learning-based web application that predicts Land Surface Temperature (LST) using environmental, geographical, and remote sensing parameters.

The system integrates machine learning, geospatial analysis, and visualization techniques to support environmental monitoring and climate-related studies. Users can input environmental parameters and obtain temperature predictions along with confidence scores, GIS visualizations, and analytical plots.

---

## Features

- Land Surface Temperature (LST) prediction
- Machine Learning-based forecasting
- Confidence score estimation
- GIS Heatmap generation
- Spatial Error Map visualization
- Time-Series temperature analysis
- Interactive Flask web interface
- Environmental and remote sensing data integration

---

## Input Parameters

The model uses the following features:

- X Coordinate
- Y Coordinate
- Latitude
- Longitude
- NDVI (Normalized Difference Vegetation Index)
- NDWI (Normalized Difference Water Index)
- NDBI (Normalized Difference Built-up Index)
- Elevation
- Precipitation
- Population Density

---

## Technology Stack

### Backend
- Python
- Flask

### Machine Learning
- Scikit-Learn
- NumPy
- Joblib

### Data Visualization
- Matplotlib

### Frontend
- HTML
- CSS
- Jinja2 Templates

---

## Project Structure

```text
3_A_SCALABLE_REMOTE_SENSING/

├── app.py
├── lst_dataset.csv
├── Notebook.ipynb
│
├── models/
│   └── model.sav
│
├── static/
│   ├── maps/
│   └── plots/
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── .ipynb_checkpoints/
```

---

## How It Works

1. User enters environmental and geographical parameters.
2. The trained machine learning model predicts Land Surface Temperature.
3. A confidence score is generated for prediction reliability.
4. GIS heatmaps are created for temperature visualization.
5. Spatial error maps display prediction uncertainty.
6. Time-series analysis visualizes seasonal temperature variations.
7. Results are displayed through the Flask web interface.

---

## Applications

- Environmental Monitoring
- Climate Change Analysis
- Urban Heat Island Studies
- Remote Sensing Research
- Smart City Planning
- Geospatial Analytics

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Peddireddy-Divya/Land-Surface-Temperature-Prediction.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## Future Enhancements

- Real-time satellite data integration
- Deep Learning-based prediction models
- Interactive GIS dashboard
- Multi-year temperature forecasting
- Cloud deployment support

---

## Skills Demonstrated

- Machine Learning
- Remote Sensing
- Environmental Data Analysis
- Flask Web Development
- Geospatial Visualization
- Data Analytics
- Python Programming

---

## Author

### Peddireddy Divya

Information Technology Student

Interested in Artificial Intelligence, Machine Learning, Remote Sensing, Environmental Analytics, and Data Science.

GitHub: https://github.com/Peddireddy-Divya

---

## License

This project is developed for educational and research purposes.