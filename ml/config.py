"""
Configuration for ML Pipeline
"""
import os

# MongoDB Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/hospital-insight")
DB_NAME = "hospital-insight"
FEEDBACK_COLLECTION = "feedbacks"
HOSPITAL_COLLECTION = "hospitals"

# Model Configuration
MODEL_PATH = "models/hospital_scoring_model.pkl"
PREPROCESSOR_PATH = "models/preprocessor.pkl"
SCALER_PATH = "models/scaler.pkl"

# Feature Configuration
SLIDER_FEATURES = [
    'cleanliness',
    'staffBehavior',
    'availability',
    'equipment',
    'amenities',
    'affordability'
]

# Tag categories (multi-hot encoding)
TAG_CATEGORIES = [
    'long_wait',
    'helpful_staff',
    'clean_facility',
    'poor_hygiene',
    'rude_staff',
    'good_doctors',
    'expensive',
    'affordable',
    'modern_equipment',
    'outdated_facility'
]

# Category weights for overall score
CATEGORY_WEIGHTS = {
    'cleanliness': 0.25,
    'staffBehavior': 0.20,
    'availability': 0.15,
    'equipment': 0.15,
    'amenities': 0.15,
    'affordability': 0.10
}

# Model hyperparameters
XGBOOST_PARAMS = {
    'n_estimators': 100,
    'max_depth': 5,
    'learning_rate': 0.1,
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'random_state': 42
}

# Train/Val/Test split
TRAIN_SIZE = 0.70
VAL_SIZE = 0.15
TEST_SIZE = 0.15

# Sentiment model
SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
