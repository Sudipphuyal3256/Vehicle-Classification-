import streamlit as st 
import joblib 
st.title("Vehicle Type Classifier")



model = joblib.load("knn_vehiclemodel.joblib")
Max_Speed_kmph = st.number_input(label= "Max_Speed_kmph", min_value=0.0, max_value = 100.0)
Passenger_Capacity = st.number_input(label= "Passenger_Capacity", min_value=0.0, max_value = 100.0)
Range_km = st.number_input(label= "Range_km", min_value=0.0, max_value = 100.0)
Fuel_Efficiency_kmpl = st.number_input(label= "Fuel_Efficiency_kmpl", min_value=0.0, max_value = 100.0)
Noise_Level_dB = st.number_input(label= "Noise_Level_dB", min_value=0.0, max_value = 100.0)

sample = [[Max_Speed_kmph,Passenger_Capacity,Range_km,Fuel_Efficiency_kmpl,Noise_Level_dB]]

if st.button("Predict"):
    prediction = model.predict(sample)[0]
    st.success(f"Predicted Specise is {prediction}")