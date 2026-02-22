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
    latitude : Annotated[float,Field(...,description="Enter latitude of the house")]
    housing_median_age : Annotated[float,Field(...,gt=0,description="Enter House Age")]
    total_rooms : Annotated[int,Field(...,gt=0,description="Enter Total Room")]
    total_bedrooms : Annotated[int,Field(...,gt=0,description="Enter Total Bedrooms")]
    population : Annotated[float,Field(...,gt=0,description="ENter Total Population of the area")]
    households : Annotated[float,Field(...,gt=0,description="ENter the housholds details")]
    median_income : Annotated[float,Field(...,gt=0,description="Enter Median_Income")]
    ocean_proximity : Annotated[Literal["<1H OCEAN","INLAND","NEAR BAY","NEAR OCEAN","ISLAND"],Field(...,description="Enter Ocean Proximity")]

@app.post("/predict")
def predict(data:UserInput):
    
    input_dict = data.model_dump()
    input_df = pd.DataFrame([input_dict])

    prediction = model.predict(input_df)

    return JSONResponse(status_code=200,content={"prediction is":float(prediction[0])})

