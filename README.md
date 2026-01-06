# AI-Based Predictive Maintenance for Electric Motor

## Project Overview
This project implements an **AI-based predictive maintenance system**
for an electric motor using real sensor data.

The system detects abnormal operating conditions by analyzing:
- Motor current
- Motor temperature

An unsupervised Machine Learning model (**Isolation Forest**) is used
to automatically identify anomalies without predefined thresholds.

---

## Technologies Used
- Python
- pandas
- matplotlib
- scikit-learn
- VS Code

---

## Dataset
The dataset simulates sensor readings from an electric motor during:
- Normal operation
- Abnormal behavior (potential fault)
- Return to normal after intervention

Features:
- Time
- Current (A)
- Temperature (°C)

---

## Anomaly Detection Approach
The Isolation Forest algorithm is trained on current and temperature data.
Samples classified as anomalies represent potential fault conditions
requiring maintenance intervention.

---

## Project Structure
ai-industrial-python/
│── data/
│ └── motor_data.csv
│── analysis.py
│── anomaly_detection.py
│── README.md

---

## Results
- Automatic detection of abnormal current peaks
- Visualization of anomalies on time-series data
- Fully unsupervised approach (no manual thresholds)

---

## Author
Victor Jr Dago oc 
Industrial Automation & AI Technician
