# Water Quality Prediction using Machine Learning

This project is an MCA academic project developed using Python and Machine Learning.

## Project Overview
The objective of this project is to predict water quality based on input parameters using a trained machine learning model.  
The model was developed and trained in a Jupyter Notebook, and the final prediction is served through a Streamlit web application.

## Project Structure
- `app.py` – Streamlit application for user interaction
- `water_quality_ml.ipynb` – Jupyter Notebook used for data preprocessing, model training, and evaluation
- `models/model_name.pkl` – Saved trained machine learning model used in the Streamlit app
- `requirements.txt` – Required Python libraries
- `data/water_potability.csv` – Input dataset used for training and testing

## Technologies Used
- Python
- Machine Learning (scikit-learn)
- Streamlit
- Pandas, NumPy
- Matplotlib

## How to Run the Project
1. Install dependencies:
pip install -r requirements.txt
2. Run the Streamlit app:
streamlit run app.py
