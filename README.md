
# Smart Energy Demand Forecasting

## Project Overview

In this project, I made a machine learning model that predicts electricity demand.

The model uses past electricity usage, time information, and weather data. I also added a simple anomaly detection part. If the predicted demand looks much higher or lower than normal, the app marks it as unusual usage.

## Why I Chose This Project

I chose this project because energy usage prediction is useful in real life. It can help understand future electricity needs and notice unusual energy usage patterns.

## Dataset

The dataset has hourly energy data and weather data.

Some columns used in this project are:

- Temperature
- Humidity
- Pressure
- Wind speed
- Cloud coverage
- Rain
- Snow
- Hour of day
- Day of week
- Previous electricity demand

The target column is:

- total load actual

## Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## What I Did

1. Loaded the energy and weather datasets
2. Cleaned the time columns
3. Merged the energy data with the weather data
4. Created time features like hour, day, month, and weekend
5. Added previous demand features
6. Trained a Linear Regression model
7. Trained a Random Forest model
8. Compared the model results
9. Made charts to explain the data
10. Created a simple Streamlit app

## Models Used

I used two models:

- Linear Regression
- Random Forest Regressor

The Random Forest model performed better, so I used it as the final model.

## Final Random Forest Results

- MAE: 366.39
- RMSE: 594.67
- R2 Score: 0.983

## Charts Included

- Electricity demand over time
- Temperature vs electricity demand
- Actual vs predicted demand
- Simple anomaly detection
- Feature importance

## What I Learned

From this project, I learned how to work with time-based data and how past values can help predict future electricity demand.

I also learned how to combine weather data with energy data and use it in a machine learning model.

## How to Run the App

Install the needed libraries:

pip install -r requirements.txt

Run the app:

streamlit run app.py

## Resume Bullet

Smart Energy Demand Forecasting | Python, Pandas, Scikit-learn, Streamlit

Built a time-series forecasting model to predict electricity demand using historical consumption and weather data, with a simple anomaly detection feature to identify unusual energy usage patterns.
