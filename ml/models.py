"""
ML Models for Hospital Scoring
"""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from xgboost import XGBRegressor
from config import XGBOOST_PARAMS, CATEGORY_WEIGHTS, SLIDER_FEATURES
import joblib

class HospitalScoringModel:
    def __init__(self, model_type='xgboost'):
        """
        Initialize scoring model
        
        Args:
            model_type: 'xgboost' or 'linear'
        """
        self.model_type = model_type
        
        if model_type == 'xgboost':
            self.model = XGBRegressor(**XGBOOST_PARAMS)
        elif model_type == 'linear':
            self.model = LinearRegression()
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        self.is_trained = False
    
    def train(self, X_train, y_train):
        """
        Train the model
        
        Args:
            X_train: Training features
            y_train: Training targets
        """
        print(f"Training {self.model_type} model...")
        self.model.fit(X_train, y_train)
        self.is_trained = True
        print(f"{self.model_type} model trained")
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X: Feature matrix
            
        Returns:
            Predictions (clipped to 0-5 range)
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        predictions = self.model.predict(X)
        # Clip to valid range
        return np.clip(predictions, 0, 5)
    
    def evaluate(self, X, y_true):
        """
        Evaluate model performance
        
        Args:
            X: Feature matrix
            y_true: True labels
            
        Returns:
            Dictionary of metrics
        """
        y_pred = self.predict(X)
        
        metrics = {
            'rmse': np.sqrt(mean_squared_error(y_true, y_pred)),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred)
        }
        
        return metrics
    
    def get_feature_importance(self, feature_names):
        """
        Get feature importance (for tree-based models)
        
        Args:
            feature_names: List of feature names
            
        Returns:
            Dictionary of feature importances
        """
        if self.model_type == 'xgboost':
            importances = self.model.feature_importances_
            return dict(zip(feature_names, importances))
        elif self.model_type == 'linear':
            coefficients = self.model.coef_
            return dict(zip(feature_names, coefficients))
        else:
            return {}
    
    def save(self, filepath):
        """Save model to disk"""
        joblib.dump(self, filepath)
        print(f"Model saved to {filepath}")
    
    @staticmethod
    def load(filepath):
        """Load model from disk"""
        model = joblib.load(filepath)
        print(f"Model loaded from {filepath}")
        return model


class CategoryScorer:
    """
    Calculate category-wise scores from slider ratings
    """
    @staticmethod
    def calculate_category_scores(slider_ratings):
        """
        Calculate individual category scores
        
        Args:
            slider_ratings: Dict with keys from SLIDER_FEATURES
            
        Returns:
            Dict with category scores
        """
        return {
            'cleanliness': slider_ratings.get('cleanliness', 3.0),
            'staffBehavior': slider_ratings.get('staffBehavior', 3.0),
            'availability': slider_ratings.get('availability', 3.0),
            'amenities': slider_ratings.get('amenities', 3.0),
            'equipment': slider_ratings.get('equipment', 3.0),
            'affordability': slider_ratings.get('affordability', 3.0)
        }
    
    @staticmethod
    def calculate_overall_score(category_scores):
        """
        Calculate weighted overall score
        
        Args:
            category_scores: Dict with category scores
            
        Returns:
            Overall score (0-5)
        """
        overall = sum(
            category_scores.get(cat, 3.0) * weight
            for cat, weight in CATEGORY_WEIGHTS.items()
        )
        return round(np.clip(overall, 0, 5), 2)
