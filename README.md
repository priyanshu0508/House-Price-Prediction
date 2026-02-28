# 🏠 House Price Prediction System

## Project Overview

This project implements an end-to-end machine learning solution to predict residential property prices based on structural and location features. The system automates property valuation using supervised regression models and provides a web-based interface for real-time price estimation.

The solution covers the complete machine learning lifecycle including data preprocessing, model training, evaluation, interpretation, and deployment.

---

## Business Problem

Accurate property valuation is critical for real estate agencies, buyers, sellers, and financial institutions. Manual estimation is time-consuming and subjective. This system predicts house prices automatically using historical property data.

---

## Objectives

* Predict house prices using property features
* Compare multiple machine learning algorithms
* Evaluate model performance using multiple metrics
* Interpret feature importance
* Deploy model via web interface

---

## Dataset Description

The dataset contains residential property attributes and corresponding market prices.

### Features

| Feature       | Description                  | Type        |
| ------------- | ---------------------------- | ----------- |
| Property_ID   | Unique property identifier   | Categorical |
| Area          | Property size in square feet | Numeric     |
| Bedrooms      | Number of bedrooms           | Numeric     |
| Bathrooms     | Number of bathrooms          | Numeric     |
| Age           | Property age in years        | Numeric     |
| Location      | Area category                | Categorical |
| Property_Type | Property category            | Categorical |
| Price         | Market price                 | Target      |

---

## Project Structure

```
HousePriceML/
│
├── data/
│   └── house_prices.csv
│
├── notebooks/
│   └── house_price_project.ipynb
│
├── models/
│   └── house_price_model.pkl
│
├── src/
│   └── web_app.py
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## Machine Learning Methodology

### Data Preprocessing

* Numeric features scaled using StandardScaler
* Categorical features encoded using OneHotEncoder
* Combined using ColumnTransformer
* Pipeline ensures consistent preprocessing

### Algorithms Implemented

* Linear Regression
* Random Forest Regressor
* Gradient Boosting Regressor

### Model Selection

Models compared using:

* MAE
* RMSE
* MAPE
* R²
* Cross-validation R²

Best model selected based on highest R².

---

## Model Evaluation Results

Each algorithm was evaluated on unseen test data.

Metrics used:

* Mean Absolute Error (MAE)
* Root Mean Squared Error (RMSE)
* Mean Absolute Percentage Error (MAPE)
* R² Score
* 5-fold Cross-Validation

Residual and prediction plots were also analyzed to assess model reliability.

---

## Feature Importance Interpretation

Tree-based models identified key predictors of price:

* Area → strongest influence
* Location → major premium factor
* Property Type → structural category effect
* Bedrooms/Bathrooms → moderate impact
* Age → depreciation factor

---

## Web Application

A Flask web interface allows users to input property details and receive predicted prices.

Inputs:

* Area
* Bedrooms
* Bathrooms
* Age
* Location
* Property Type

Output:

* Estimated property price

---

## Installation & Setup

Clone or download project.

Install dependencies:

```
pip install pandas numpy scikit-learn matplotlib seaborn flask
```

Run application:

```
python src/web_app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## Model Persistence

The trained model is stored as:

```
models/house_price_model.pkl
```

The Flask app loads this model for predictions.

---

## API Documentation

Endpoint:

```
POST /
```

Inputs (form fields):

* Area (float)
* Bedrooms (int)
* Bathrooms (int)
* Age (int)
* Location (string)
* Property_Type (string)

Output:

Predicted price displayed in UI.

---

## Troubleshooting

Model file not found
→ Ensure models/house_price_model.pkl exists

Template not found
→ Ensure templates/index.html exists

Invalid input error
→ Enter numeric values for Area, Bedrooms, Bathrooms, Age

---

## Conclusion

The project successfully demonstrates an end-to-end machine learning pipeline for real estate price prediction, integrating preprocessing, model training, evaluation, interpretation, and deployment into a usable application.

---

