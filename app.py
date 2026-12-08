import streamlit as st
import pickle
import pandas as pd

st.title("✈️ Flight Price Prediction")

st.write("Predict your flight ticket price using Machine Learning.")

@st.cache_resource
def load_model():
    with open("flight_price_model.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

st.success("Flight Price Prediction Model Loaded Successfully!")
st.header("Enter Flight Details")
st.caption("Please enter your journey details to estimate the flight ticket price.")
st.divider()

col1, col2 = st.columns(2)

with col1:
    airline = st.selectbox(
        "Select Airline",
        ["IndiGo", "Air India", "Jet Airways", "SpiceJet",
         "Multiple carriers", "GoAir", "Vistara", "Air Asia",
         "Vistara Premium economy", "Jet Airways Business",
         "Multiple carriers Premium economy", "Trujet"]
    )

    source = st.selectbox(
        "Source",
        ["Banglore", "Kolkata", "Delhi", "Chennai", "Mumbai"]
    )

with col2:
    destination = st.selectbox(
        "Destination",
        ["New Delhi", "Banglore", "Cochin", "Kolkata", "Delhi", "Hyderabad"]
    )

    additional_info = st.selectbox(
        "Additional Information",
        ["No info", "In-flight meal not included",
         "No check-in baggage included", "1 Short layover",
         "1 Long layover", "2 Long layover", "Change airports",
         "Business class", "Red-eye flight"]
    )
col1, col2 = st.columns(2)

with col1:
    journey_day = st.number_input("Journey Day", 1, 31, 15)
    journey_month = st.number_input("Journey Month", 1, 12, 5)
    journey_year = st.number_input("Journey Year", 2019, 2030, 2019)
    dep_hour = st.number_input("Departure Hour", 0, 23, 10)
    dep_minute = st.number_input("Departure Minute", 0, 59, 0)

with col2:
    arrival_hour = st.number_input("Arrival Hour", 0, 23, 13)
    arrival_minute = st.number_input("Arrival Minute", 0, 59, 0)
    duration_hours = st.number_input("Duration (Hours)", 0.0, 50.0, 2.5)
    total_stops = st.selectbox("Total Stops", [0, 1, 2, 3, 4])
feature_columns = [
    'Duration_hours', 'Journey_Day', 'Journey_Month', 'Journey_Year',
    'Dep_Hour', 'Dep_Minute', 'Arrival_Hour', 'Arrival_Minute',
    'Total_Stops_num',
    'Airline_Air India', 'Airline_GoAir', 'Airline_IndiGo',
    'Airline_Jet Airways', 'Airline_Jet Airways Business',
    'Airline_Multiple carriers',
    'Airline_Multiple carriers Premium economy',
    'Airline_SpiceJet', 'Airline_Trujet', 'Airline_Vistara',
    'Airline_Vistara Premium economy',
    'Source_Chennai', 'Source_Delhi', 'Source_Kolkata', 'Source_Mumbai',
    'Destination_Cochin', 'Destination_Delhi',
    'Destination_Hyderabad', 'Destination_Kolkata',
    'Destination_New Delhi',
    'Additional_Info_1 Short layover',
    'Additional_Info_2 Long layover',
    'Additional_Info_Business class',
    'Additional_Info_Change airports',
    'Additional_Info_In-flight meal not included',
    'Additional_Info_No check-in baggage included',
    'Additional_Info_No info',
    'Additional_Info_Red-eye flight'
]

input_data = {col: 0 for col in feature_columns}

input_data['Duration_hours'] = duration_hours
input_data['Journey_Day'] = journey_day
input_data['Journey_Month'] = journey_month
input_data['Journey_Year'] = journey_year
input_data['Dep_Hour'] = dep_hour
input_data['Dep_Minute'] = dep_minute
input_data['Arrival_Hour'] = arrival_hour
input_data['Arrival_Minute'] = arrival_minute
input_data['Total_Stops_num'] = total_stops

if airline != "Air Asia":
    input_data[f"Airline_{airline}"] = 1

if source != "Banglore":
    input_data[f"Source_{source}"] = 1

if destination != "Banglore":
    input_data[f"Destination_{destination}"] = 1

if additional_info != "1 Long layover":
    input_data[f"Additional_Info_{additional_info}"] = 1   
input_df = pd.DataFrame([input_data], columns=feature_columns)
if st.button("Predict Flight Price"):
    prediction = model.predict(input_df)

    st.subheader("Predicted Flight Ticket Price")
    st.success(f"₹ {prediction[0]:,.2f}")


    