import streamlit as st
import pandas as pd
import pickle

pickle_in = open('D:\Studies\Jupyter Projects/extratrees_model.pkl', 'rb')
classifier = pickle.load(pickle_in)

st.title("Water Quality Prediction")

# ph = st.number_input("PH")
hd = st.number_input("Hardness")
sd = st.number_input("Solids")
# cl = st.number_input("Chloramines")
sl = st.number_input("Sulfate")
cd = st.number_input("Conductivity")
# oc = st.number_input("Organic carbon")
tm = st.number_input("Trihalomethanes")
# tb = st.number_input("Turbidity")

user_inputs = pd.DataFrame({
        'Hardness': [hd],
        'Solids': [sd],
        'Sulfate': [sl],
        'Conductivity': [cd],
        'Trihalomethanes': [tm]
    })

scaler_path = 'D:\Studies\Jupyter Projects/scaler.pkl'
with open(scaler_path, 'rb') as f:
    scaler = pickle.load(f)

normalized_inputs = scaler.transform(user_inputs)

btn = st.button("Predict")
if btn:

    prediction = classifier.predict(normalized_inputs)
    st.subheader('Prediction Result')

    if prediction == 1:
        st.write("The water is drinkable.")
    else:
        st.write("The water is not drinkable.")
