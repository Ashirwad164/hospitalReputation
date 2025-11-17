"""
Advanced FastAPI ML Service with MongoDB Integration
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import numpy as np
from pymongo import MongoClient
from datetime import datetime
import os

from config import MONGO_URI, DB_NAME, HOSPITAL_COLLECTION, SLIDER_FEATURES
from models import HospitalScoringModel, CategoryScorer
from preprocessor import FeaturePreprocessor
from sentiment_analyzer import SentimentAnalyzer

app = FastAPI(title="Hospital Reputation ML API - Advanced")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
model = None
preprocessor = None
sentiment_analyzer = None
mongo_client = None
db = None

class FeedbackInput(BaseModel):
    """Input schema for feedback scoring"""
    cleanliness: float = Field(..., ge=1, le=5)
    staffBehavior: float = Field(..., ge=1, le=5)
    availability: float = Field(..., ge=1, le=5)
    equipment: float = Field(..., ge=1, le=5)
    amenities: float = Field(..., ge=1, le=5)
    affordability: float = Field(..., ge=1, le=5)
    comment: Optional[str] = ""
    tags: Optional[List[str]] = []
    hospitalId: Optional[str] = None
    userId: Optional[str] = None

class ScoringOutput(BaseModel):
    """Output schema for scoring"""
    overall_score: float
    category_scores: dict
    sentiment_score: float
    predicted_rating: float

@app.on_event("startup")
async def startup_event():
    """Load models and connect to MongoDB on startup"""
    global model, preprocessor, sentiment_analyzer, mongo_client, db
    
    try:
        print("Loading ML models...")
        model = HospitalScoringModel.load('models/hospital_scoring_model.pkl')
        preprocessor = FeaturePreprocessor.load('models/preprocessor.pkl')
        sentiment_analyzer = SentimentAnalyzer()
        
        print("Connecting to MongoDB...")
        mongo_client = MongoClient(MONGO_URI)
        db = mongo_client[DB_NAME]
        
        print("✓ ML Service ready!")
    except Exception as e:
        print(f"Warning: Could not load models - {e}")
        print("Service will use fallback scoring")

@app.get("/")
def root():
    return {
        "message": "Hospital Reputation ML API - Advanced",
        "status": "running",
        "model_loaded": model is not None,
        "mongodb_connected": db is not None
    }

@app.post("/predict", response_model=ScoringOutput)
def predict_score(input_data: FeedbackInput):
    """
    Predict hospital scores from feedback
    
    Returns overall score, category scores, and sentiment
    """
    try:
        # Calculate category scores
        category_scores = CategoryScorer.calculate_category_scores({
            'cleanliness': input_data.cleanliness,
            'staffBehavior': input_data.staffBehavior,
            'availability': input_data.availability,
            'equipment': input_data.equipment,
            'amenities': input_data.amenities,
            'affordability': input_data.affordability
        })
        
        # Calculate weighted overall score
        overall_score = CategoryScorer.calculate_overall_score(category_scores)
        
        # Analyze sentiment
        sentiment_score = 2.5
        if input_data.comment and sentiment_analyzer:
            sentiment_score = sentiment_analyzer.analyze(input_data.comment)
        
        # ML model prediction (if available)
        predicted_rating = overall_score
        if model and preprocessor:
            try:
                # Prepare features
                import pandas as pd
                feature_dict = {
                    'cleanliness': [input_data.cleanliness],
                    'staffBehavior': [input_data.staffBehavior],
                    'availability': [input_data.availability],
                    'equipment': [input_data.equipment],
                    'amenities': [input_data.amenities],
                    'affordability': [input_data.affordability],
                    'sentiment_score': [sentiment_score],
                    'tags': [input_data.tags]
                }
                df = pd.DataFrame(feature_dict)
                
                # Transform and predict
                X = preprocessor.transform(df)
                predicted_rating = float(model.predict(X)[0])
            except Exception as e:
                print(f"ML prediction error: {e}")
                predicted_rating = overall_score
        
        return ScoringOutput(
            overall_score=overall_score,
            category_scores=category_scores,
            sentiment_score=sentiment_score,
            predicted_rating=predicted_rating
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Scoring error: {str(e)}")

@app.post("/score-and-save")
async def score_and_save(input_data: FeedbackInput):
    """
    Score feedback and save to MongoDB
    """
    try:
        # Get scores
        scores = predict_score(input_data)
        
        # Save to MongoDB if connected
        if db and input_data.hospitalId:
            # Update hospital ratings
            hospital_collection = db[HOSPITAL_COLLECTION]
            
            hospital = hospital_collection.find_one({"_id": input_data.hospitalId})
            if hospital:
                # Add new rating
                ratings = hospital.get('ratings', [])
                ratings.append(scores.predicted_rating)
                
                # Calculate new average
                avg_rating = sum(ratings) / len(ratings)
                
                # Update hospital
                hospital_collection.update_one(
                    {"_id": input_data.hospitalId},
                    {
                        "$set": {
                            "ratings": ratings,
                            "averageRating": round(avg_rating, 2),
                            "updatedAt": datetime.utcnow()
                        }
                    }
                )
        
        return {
            "success": True,
            "scores": scores.dict(),
            "message": "Feedback scored and saved"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Save error: {str(e)}")

@app.post("/predict-from-text")
async def predict_from_text(data: dict):
    """
    Predict ratings from comment text only
    Uses sentiment analysis to infer slider ratings
    """
    try:
        comment = data.get("comment", "")
        
        if not comment or len(comment.strip()) == 0:
            raise HTTPException(status_code=400, detail="Comment text is required")
        
        # Analyze sentiment
        sentiment_score = 2.5
        if sentiment_analyzer:
            sentiment_score = sentiment_analyzer.analyze(comment)
        
        # Map sentiment to slider ratings
        # Sentiment 0-5 maps to ratings 1-5
        # Use sentiment as base, add slight variations per category
        # Adjust sentiment to rating scale: 0-2.5 -> 1-3, 2.5-5 -> 3-5
        if sentiment_score < 2.5:
            base_rating = 1.0 + (sentiment_score / 2.5) * 2.0  # Maps 0-2.5 to 1-3
        else:
            base_rating = 3.0 + ((sentiment_score - 2.5) / 2.5) * 2.0  # Maps 2.5-5 to 3-5
        
        base_rating = max(1.0, min(5.0, base_rating))
        
        # Infer ratings with slight variations based on keywords
        text_lower = comment.lower()
        
        # Cleanliness
        cleanliness = base_rating
        if any(word in text_lower for word in ['clean', 'hygiene', 'tidy', 'spotless']):
            cleanliness = min(5.0, base_rating + 0.5)
        elif any(word in text_lower for word in ['dirty', 'unhygienic', 'filthy', 'messy']):
            cleanliness = max(1.0, base_rating - 1.5)
        
        # Staff Behavior
        staff_behavior = base_rating
        if any(word in text_lower for word in ['helpful', 'kind', 'caring', 'professional', 'polite', 'friendly']):
            staff_behavior = min(5.0, base_rating + 0.5)
        elif any(word in text_lower for word in ['rude', 'unprofessional', 'disrespectful', 'arrogant']):
            staff_behavior = max(1.0, base_rating - 1.5)
        
        # Availability
        availability = base_rating
        if any(word in text_lower for word in ['available', 'accessible', 'quick', 'prompt', 'immediate']):
            availability = min(5.0, base_rating + 0.5)
        elif any(word in text_lower for word in ['wait', 'waiting', 'delay', 'unavailable', 'busy']):
            availability = max(1.0, base_rating - 1.0)
        
        # Equipment
        equipment = base_rating
        if any(word in text_lower for word in ['modern', 'advanced', 'latest', 'state-of-art', 'well-equipped']):
            equipment = min(5.0, base_rating + 0.5)
        elif any(word in text_lower for word in ['outdated', 'old equipment', 'poor equipment', 'lacking']):
            equipment = max(1.0, base_rating - 1.0)
        
        # Amenities
        amenities = base_rating
        if any(word in text_lower for word in ['comfortable', 'facilities', 'amenities', 'convenient']):
            amenities = min(5.0, base_rating + 0.3)
        elif any(word in text_lower for word in ['uncomfortable', 'poor facilities', 'lacking amenities']):
            amenities = max(1.0, base_rating - 0.8)
        
        # Affordability
        affordability = base_rating
        if any(word in text_lower for word in ['affordable', 'reasonable', 'cheap', 'economical', 'value']):
            affordability = min(5.0, base_rating + 0.5)
        elif any(word in text_lower for word in ['expensive', 'costly', 'overpriced', 'pricey']):
            affordability = max(1.0, base_rating - 1.0)
        
        # Round to 1 decimal
        predicted_ratings = {
            "cleanliness": round(cleanliness, 1),
            "staffBehavior": round(staff_behavior, 1),
            "availability": round(availability, 1),
            "equipment": round(equipment, 1),
            "amenities": round(amenities, 1),
            "affordability": round(affordability, 1),
            "sentiment_score": round(sentiment_score, 1)
        }
        
        return predicted_ratings
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "preprocessor_loaded": preprocessor is not None,
        "sentiment_analyzer_loaded": sentiment_analyzer is not None,
        "mongodb_connected": db is not None
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5001)
