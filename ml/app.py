"""
FastAPI ML Microservice for Hospital Rating Prediction
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from predict import predict

app = FastAPI(title="Hospital Rating ML API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RatingInput(BaseModel):
    cleanliness: int = Field(..., ge=1, le=5, description="Cleanliness rating (1-5)")
    staffBehavior: int = Field(..., ge=1, le=5, description="Staff behavior rating (1-5)")
    availability: int = Field(..., ge=1, le=5, description="Availability rating (1-5)")
    equipment: int = Field(..., ge=1, le=5, description="Equipment rating (1-5)")
    amenities: int = Field(..., ge=1, le=5, description="Amenities rating (1-5)")
    affordability: int = Field(..., ge=1, le=5, description="Affordability rating (1-5)")

class RatingOutput(BaseModel):
    predicted_rating: float

@app.get("/")
def root():
    return {"message": "Hospital Rating ML API", "status": "running"}

@app.post("/predict", response_model=RatingOutput)
def predict_rating(input_data: RatingInput):
    """
    Predict hospital rating based on feedback parameters
    """
    try:
        result = predict(input_data.dict())
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5001)

