# 🏡 California House Price Prediction

**A Machine Learning Regression Project**

---

## 1. Project Overview

This project focuses on predicting median house values in California using Machine Learning regression techniques. It applies regression algorithms to estimate property values based on selected housing and geographical features and compares their performance to identify the most suitable model.

The final selected model is deployed through an interactive Streamlit application called **HOMESCAPE – Smart Property Valuation**.

## 2. Dataset Description

The project uses the **California Housing Dataset** obtained from Scikit-learn.

**Dataset Information:**
- **Total records:** 20,640
- **Original input features:** 8
- **Target variable:** `MedHouseVal`
- **Missing values:** None
- **Duplicate records:** None

The target variable represents the median house value, measured in units of $100,000.

## 3. Project Workflow

The project followed these major stages:

1. Project setup, importing libraries and loading the dataset.
2. Exploratory Data Analysis (EDA).
3. Data visualization and analysis of feature relationships.
4. Data preprocessing and train-test splitting.
5. Feature selection and scaling.
6. Model development using Linear Regression and Random Forest Regressor.
7. Model evaluation and interpretation of performance metrics.
8. Visualization and interpretation of actual versus predicted values.
9. Final model comparison and interpretation.
10. Selection and saving of the final model.
11. Development of an interactive Streamlit application for house price prediction.

## 4. Feature Selection

Feature selection was performed using **SelectKBest** with the `f_regression` scoring function.

Six features were selected for the final model:

| Feature | Description |
|---|---|
| `MedInc` | Median Income |
| `HouseAge` | House Age |
| `AveRooms` | Average Rooms |
| `AveBedrms` | Average Bedrooms |
| `Latitude` | Geographical Latitude |
| `Longitude` | Geographical Longitude |

The features `Population` and `AveOccup` were excluded from the final model.

## 5. Machine Learning Models

Two regression algorithms were developed and evaluated:

**Linear Regression**
- Used as a baseline model for predicting house values.
- Establishes a performance reference for comparison.

**Random Forest Regressor**
- Used to capture more complex relationships between housing features and median house values.
- Evaluated against Linear Regression to determine the better-performing model.

## 6. Model Evaluation and Comparison

The models were evaluated using two performance metrics:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted values. Lower values indicate better predictive performance.
- **R² Score:** Measures the proportion of variation in the target variable explained by the model. Higher values indicate better performance.

### Final Model Comparison

| Model | MAE | R² Score |
|---|---:|---:|
| Linear Regression | 0.533968 | 0.574969 |
| Random Forest | 0.339044 | 0.797420 |

### Model Selection and Interpretation

Based on the final evaluation results, **Random Forest Regressor** was selected as the preferred model.

It achieved a lower MAE of **0.332456** and a higher R² score of **0.802022**, compared to Linear Regression, which recorded an MAE of **0.533968** and an R² score of **0.574969**.

This indicates that Random Forest produced more accurate predictions and explained a greater proportion of the variation in median house values. Therefore, it was selected as the final model for deployment.

## 7. Actual vs. Predicted Values

An actual versus predicted values visualization was used to examine how closely the Random Forest model's predictions aligned with the actual house values.

The visualization provides a visual assessment of the model's predictive performance, with points closer to the reference line indicating predictions closer to the actual values.

## 8. Streamlit Application – HOMESCAPE

**HOMESCAPE – Smart Property Valuation** is an interactive house price prediction application developed using Streamlit.

The application allows users to enter six housing and geographical features:

- Median Income
- House Age
- Average Rooms
- Average Bedrooms
- Latitude
- Longitude

Using the trained Random Forest model, the application generates an estimated median house value based on the information entered.

The predicted value is converted into US dollars for easier interpretation.

## 9. Technologies and Libraries Used

- **Python** – Programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical operations.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical data visualization.
- **Scikit-learn** – Data preprocessing, feature selection and machine learning.
- **Streamlit** – Interactive application development.
- **Joblib** – Model serialization and saving.
- **Jupyter Notebook** – Model development and experimentation.

## 10. Project Files

| File | Description |
|---|---|
| Jupyter Notebook (`.ipynb`) | Contains the project workflow, data exploration, preprocessing, model development and evaluation. |
| `streamlit_app.py` | Streamlit application code. |
| `random_forest_model.pkl` | Saved final Random Forest model. |
| `feature_selector.pkl` | Saved feature selection object. |
| `scaler.pkl` | Saved feature scaling object. |
| `requirements.txt` | Required project dependencies. |
| `README.md` | Project documentation. |

## 11. Conclusion

This project demonstrates the application of Machine Learning regression techniques to California house price prediction.

After developing and comparing Linear Regression and Random Forest Regressor, Random Forest was identified as the better-performing model based on its lower MAE and higher R² score.

The final model was integrated into **HOMESCAPE**, providing an interactive platform for estimating median house values from selected housing and geographical features.

---

**Note:** The model generates estimated median house values based on patterns learned from the California Housing dataset. Its predictions should not be interpreted as formal property appraisals.