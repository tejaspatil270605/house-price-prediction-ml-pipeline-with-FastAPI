import streamlit as st 
import requests

api_url = "http://127.0.0.1:8000/predict"

st.title("House Price Prediction App")
st.image("house_image.jpg")
st.write("Enter The Details")


# Input_fields

longitude = st.number_input("Location Longitude :")
latitude = st.number_input("Location Latitude :")
housing_median_age = st.number_input("Age Of The House (Years) :")
total_rooms = st.number_input("Total Room In Area :")
total_bedrooms = st.number_input("Total Bedrooms In Area :")
population = st.number_input("Total Population Of Area :")
households = st.number_input("Number Of Families In This Area :")
median_income = st.number_input("Average Income In This Area :")
ocean_proximity = st.selectbox("Distance From Ocean",options=["Less Than 1 Hour From Ocean",
                                                              "Inland (Away From Ocean)","Near Bay Area (Like Coastal Area)","Near Ocean","Island"])

if st.button("Predict House Price"):
    input_data = {
        "longitude" : longitude,
        "latitude" : latitude,
        "housing_median_age" : housing_median_age,
        "total_rooms" : total_rooms,
        "total_bedrooms" : total_bedrooms,
        "population" : population,
        "households" : households,
        "median_income" : median_income,
        "ocean_proximity" : ocean_proximity
    }
    
    try:
        response = requests.post(api_url,json=input_data)
        if response.status_code == 200:
            result =  response.json()
            st.success(f"Predicted House Price is : **{result['prediction is']}**")
        else:
            st.error(f"API Error : {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the fast api")

        