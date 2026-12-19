# Bangalore House Price Predictor

A machine learning web app that predicts house prices in Bangalore from location, total sqft, bathrooms and BHK.

**Live app:** https://bangalore-housepricepredictor.streamlit.app/


## What I did
- Cleaned the Bengaluru House Price dataset (about 13,000 listings): converted `size` to BHK, fixed sqft ranges, grouped rare locations as "other"
- Removed outliers: too little sqft per bedroom, too many bathrooms, extreme price per sqft
- Compared Linear Regression and Random Forest
- Saved the model and deployed it as a Streamlit web app

## Results
| Step | R² score |
|---|---|
| Linear Regression (before removing price outliers) | 0.44 |
| Linear Regression (after removing price outliers) | 0.72 |
| Random Forest, 100 trees | 0.77 |
| Final deployed model (Random Forest, 50 trees) | 0.74 |

I used the smaller 50-tree model for deployment because of file size limits on GitHub and free hosting.

## Tech used
Python, pandas, scikit-learn, Streamlit, joblib

## Files
- `house_price_prediction.ipynb`: data cleaning, training and comparison
- `app.py`: the Streamlit web app
- `house_model.pkl`: trained model
- `columns.json`: column names the model expects
- `requirements.txt`: packages needed

## What I learned
## What I learned
- Cleaning the data was far more important than the model itself. Getting rid of the outliers (the impossible sqft per bedroom, the wildly out of line prices) took my R² from 0.44 all the way up to 0.72.
- Random Forest beat out Linear Regression (0.77 vs 0.72) as it's able to learn patterns that a linear model simply can't.
- A model has to be saved (using joblib) and deployed with the exact same columns that it was trained on or the app will give incorrect results.
- I debugged a number of real problems along the way: Python version mismatch, file names with (1) in them and a broken empty model file on GitHub.

## Data source
Bengaluru House Price Data from Kaggle.
