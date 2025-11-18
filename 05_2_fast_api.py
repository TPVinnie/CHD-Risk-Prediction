"""
Simple FastAPI for CHD Prediction (Without LLM)
"""
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import pandas as pd
import numpy as np
import glob


from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="NHIS CHD Prediction API")


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Load model artifacts
run_folders = sorted(glob.glob('models/run_*'))
latest_run = run_folders[-1] if run_folders else None

if not latest_run:
    raise FileNotFoundError("No model runs found in models/ folder")

print(f"✓ Loading models from: {latest_run}")

model_files = glob.glob(f'{latest_run}/best_model_*.pkl')
if not model_files:
    raise FileNotFoundError(f"No model found in {latest_run}")

model_path = model_files[0]
print(f"✓ Found model: {model_path}")

model = joblib.load(model_path)
# Replace the scaler/imputer loading with:

scaler_files = glob.glob(f'{latest_run}/scaler*.pkl')
imputer_files = glob.glob(f'{latest_run}/imputer*.pkl')

if not scaler_files or not imputer_files:
    raise FileNotFoundError(f"Missing scaler or imputer in {latest_run}")

scaler = joblib.load(scaler_files[0])
imputer = joblib.load(imputer_files[0])

print(f"✓ Loaded scaler: {scaler_files[0]}")
print(f"✓ Loaded imputer: {imputer_files[0]}")

class PatientInput(BaseModel):
    age: int = Field(..., ge=18, le=120, description="Age in years")
    sex: int = Field(..., ge=1, le=2, description="1=Male, 2=Female")
    region: int = Field(3, ge=1, le=4, description="Region: 1=NE, 2=MW, 3=South, 4=West")
    has_diabetes: int = Field(0, ge=0, le=1, description="0=No, 1=Yes")
    has_hypertension: int = Field(0, ge=0, le=1, description="0=No, 1=Yes")
    health_status: int = Field(3, ge=1, le=5, description="1=Excellent, 5=Poor")
    smoking_status: int = Field(4, ge=1, le=4, description="1=Daily, 2=SomeDays, 3=Former, 4=Never")
    education: int = Field(3, ge=1, le=4, description="1=<HS, 2=HS, 3=College, 4=Grad")
    no_insurance: int = Field(2, ge=1, le=2, description="1=Not covered, 2=Covered")
    hispanic: int = Field(2, ge=1, le=2, description="1=Hispanic, 2=Not Hispanic")
    race: int = Field(1, ge=1, le=7, description="1=White, 2=Black, 3=Asian, etc")
    
    class Config:
        schema_extra = {
            "example": {
                "age": 65,
                "sex": 1,
                "region": 3,
                "has_diabetes": 1,
                "has_hypertension": 1,
                "health_status": 3,
                "smoking_status": 3,
                "education": 2,
                "no_insurance": 2,
                "hispanic": 2,
                "race": 1
            }
        }

@app.post("/predict")
def predict(patient: PatientInput):
    # Prepare input - MUST match training feature order exactly
    features = [
        patient.age,              # agep_a
        patient.sex,              # sex_a
        patient.region,           # region
        patient.has_diabetes,     # dibev_a
        patient.has_hypertension, # hypev_a
        patient.health_status,    # phstat_a
        patient.smoking_status,   # smkcigst_a
        patient.education,        # educp_a
        patient.no_insurance,     # notcov_a
        patient.hispanic,         # hispallp_a
        patient.race              # raceallp_a
    ]
    
    # Impute, scale, predict
    features_imputed = imputer.transform([features])
    features_scaled = scaler.transform(features_imputed)
    
    prediction = int(model.predict(features_scaled)[0])
    probability = float(model.predict_proba(features_scaled)[0, 1])
    
    risk_level = "Low" if probability < 0.3 else "Moderate" if probability < 0.6 else "High"
    
    return {
        "prediction": prediction,
        "probability": round(probability, 4),
        "risk_level": f"{risk_level} Risk",
        "message": "1 = CHD Risk, 0 = No CHD Risk"
    }
    
    
@app.get("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
