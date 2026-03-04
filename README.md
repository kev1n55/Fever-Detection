# Fever-Detection
This project implements a personalized fever detection system using machine learning in Python. Instead of relying on a fixed medical threshold (such as 38 °C), the system learns an individual's normal body temperature pattern and detects abnormal readings that may indicate fever.

## Features
-Personalized temperature modeling
-Machine learning–based anomaly detection
-Detects abnormal temperature readings relative to personal baseline
-Simple Python implementation using scikit-learn
-Easily extendable for real-time sensors or wearable health devices

## Technologies Used
-Python
-NumPy
-Scikit-learn (Isolation Forest)

## How It Works
A dataset of normal body temperature readings is collected from the user.
The machine learning model is trained on this data to learn the user's normal temperature distribution.
When a new temperature reading is entered, the model evaluates whether it is normal or anomalous.
If the reading is detected as an anomaly, the system flags it as a possible fever.

## Potential Applications
-Wearable health monitoring systems
-Smart thermometers
-Early detection of illness
-Personalized health analytics
-Wearable health monitoring systems
-Smart thermometers
-Early detection of illness
-Personalized health analytics
