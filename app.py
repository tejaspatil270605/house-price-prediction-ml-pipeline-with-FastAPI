from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal
from Custom_Transformer import IQR_clipping
from enum import Enum
import pandas as pd 
import joblib 
import os 

Joblib_Directory = 'pkl_file'
os.makedirs(Joblib_Directory,exist_ok=True)

model = joblib.load(os.path.join(Joblib_Directory,"model_pipeline.pkl"))

app = FastAPI()

class UserInput(BaseModel):
    longitude : Annotated[float,Field(...,description="Enter Longitude Of House")]
    latitude : Annotated[float,Field(...,description="Enter latitude Of House")]
    housing_median_age : Annotated[float,Field(...,gt=0,description="Enter House Age")]
    total_rooms : Annotated[int,Field(...,gt=0,description="Enter Total Room")]
    total_bedrooms : Annotated[int,Field(...,gt=0,description="Enter Total Bedrooms")]
    population : Annotated[float,Field(...,gt=0,description="Enter Total Population of the Area")]
    households : Annotated[float,Field(...,gt=0,description="Enter the Total Families in This Area")]
    median_income : Annotated[float,Field(...,gt=0,description="Enter Average Income")]
    ocean_proximity : Annotated[Literal["Less Than 1 Hour From Ocean",
                                                              "Inland (Away From Ocean)",
                                                              "Near Bay Area (Like Coastal Area)",
                                                              "Near Ocean",
                                                              "Island"],Field(...,description="Enter Ocean Proximity")]

@app.post("/predict")
def predict(data:UserInput):
    
    input_dict = data.model_dump()
    input_df = pd.DataFrame([input_dict])

    prediction = model.predict(input_df)

    return JSONResponse(status_code=200,content={"prediction is":round(float(prediction[0]),2)})

