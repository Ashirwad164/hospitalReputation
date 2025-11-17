"""
Feature Engineering and Preprocessing Pipeline
"""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MultiLabelBinarizer
from config import SLIDER_FEATURES, TAG_CATEGORIES
import joblib

class FeaturePreprocessor:
    def __init__(self):
        """Initialize preprocessor"""
        self.scaler = StandardScaler()
        self.mlb = MultiLabelBinarizer(classes=TAG_CATEGORIES)
        self.is_fitted = False
    
    def fit(self, df):
        """
        Fit preprocessor on training data
        
        Args:
            df: Training dataframe
        """
        print("Fitting preprocessor...")
        
        # Fit scaler on slider features + sentiment
        numeric_features = SLIDER_FEATURES + ['sentiment_score']
        self.scaler.fit(df[numeric_features])
        
        # Fit multi-label binarizer on tags
        tags_list = df['tags'].tolist()
        self.mlb.fit(tags_list)
        
        self.is_fitted = True
        print("Preprocessor fitted")
    
    def transform(self, df):
        """
        Transform data using fitted preprocessor
        
        Args:
            df: Dataframe to transform
            
        Returns:
            Transformed feature matrix (numpy array)
        """
        if not self.is_fitted:
            raise ValueError("Preprocessor must be fitted before transform")
        
        # Scale numeric features
        numeric_features = SLIDER_FEATURES + ['sentiment_score']
        scaled_numeric = self.scaler.transform(df[numeric_features])
        
        # Encode tags
        tags_list = df['tags'].tolist()
        encoded_tags = self.mlb.transform(tags_list)
        
        # Concatenate all features
        X = np.hstack([scaled_numeric, encoded_tags])
        
        return X
    
    def fit_transform(self, df):
        """
        Fit and transform in one step
        
        Args:
            df: Training dataframe
            
        Returns:
            Transformed feature matrix
        """
        self.fit(df)
        return self.transform(df)
    
    def get_feature_names(self):
        """
        Get names of all features after transformation
        
        Returns:
            List of feature names
        """
        numeric_names = SLIDER_FEATURES + ['sentiment_score']
        tag_names = [f'tag_{tag}' for tag in self.mlb.classes_]
        return numeric_names + tag_names
    
    def save(self, filepath):
        """Save preprocessor to disk"""
        joblib.dump(self, filepath)
        print(f"Preprocessor saved to {filepath}")
    
    @staticmethod
    def load(filepath):
        """Load preprocessor from disk"""
        preprocessor = joblib.load(filepath)
        print(f"Preprocessor loaded from {filepath}")
        return preprocessor
