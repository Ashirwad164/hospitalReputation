"""
Data Loading and Aggregation from MongoDB and CSV
"""
import pandas as pd
import numpy as np
from pymongo import MongoClient
from config import MONGO_URI, DB_NAME, FEEDBACK_COLLECTION, SLIDER_FEATURES
from sentiment_analyzer import SentimentAnalyzer

class DataLoader:
    def __init__(self, use_mongodb=False):
        """
        Initialize data loader
        
        Args:
            use_mongodb: If True, load from MongoDB; else use CSV
        """
        self.use_mongodb = use_mongodb
        if use_mongodb:
            self.client = MongoClient(MONGO_URI)
            self.db = self.client[DB_NAME]
            self.collection = self.db[FEEDBACK_COLLECTION]
    
    def load_from_csv(self, filepath='hospital.csv'):
        """
        Load and prepare data from CSV
        
        Returns:
            DataFrame with processed features
        """
        print(f"Loading data from {filepath}...")
        df = pd.read_csv(filepath)
        
        # Drop unnamed column
        df = df.drop(columns=['Unnamed: 3'], errors='ignore')
        
        # Rename columns
        df = df.rename(columns={
            'Feedback': 'comment',
            'Sentiment Label': 'sentiment_label',
            'Ratings': 'overall_rating'
        })
        
        # Simulate slider features from overall rating with some variance
        np.random.seed(42)
        for feature in SLIDER_FEATURES:
            # Add noise around overall rating
            noise = np.random.normal(0, 0.5, len(df))
            df[feature] = np.clip(df['overall_rating'] + noise, 1, 5)
        
        # Simulate tags (multi-hot encoding)
        df['tags'] = df['comment'].apply(self._extract_tags_from_text)
        
        print(f"Loaded {len(df)} records from CSV")
        return df
    
    def load_from_mongodb(self):
        """
        Load data from MongoDB
        
        Returns:
            DataFrame with feedback data
        """
        print("Loading data from MongoDB...")
        cursor = self.collection.find()
        data = list(cursor)
        
        if not data:
            print("No data found in MongoDB")
            return pd.DataFrame()
        
        df = pd.DataFrame(data)
        print(f"Loaded {len(df)} records from MongoDB")
        return df
    
    def _extract_tags_from_text(self, text):
        """
        Extract tags from feedback text using keyword matching
        
        Args:
            text: Feedback text
            
        Returns:
            List of tags
        """
        text_lower = text.lower()
        tags = []
        
        tag_keywords = {
            'long_wait': ['wait', 'waiting', 'delay', 'slow'],
            'helpful_staff': ['helpful', 'kind', 'caring', 'nice staff'],
            'clean_facility': ['clean', 'hygiene', 'tidy'],
            'poor_hygiene': ['dirty', 'unhygienic', 'filthy'],
            'rude_staff': ['rude', 'unprofessional', 'disrespectful'],
            'good_doctors': ['good doctor', 'expert', 'experienced doctor'],
            'expensive': ['expensive', 'costly', 'overpriced'],
            'affordable': ['affordable', 'reasonable', 'economical'],
            'modern_equipment': ['modern', 'advanced', 'latest equipment'],
            'outdated_facility': ['outdated', 'old equipment', 'poor facility']
        }
        
        for tag, keywords in tag_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                tags.append(tag)
        
        return tags
    
    def prepare_features(self, df):
        """
        Prepare features for model training
        
        Args:
            df: Raw dataframe
            
        Returns:
            DataFrame with all features ready
        """
        print("Preparing features...")
        
        # Ensure slider features exist
        for feature in SLIDER_FEATURES:
            if feature not in df.columns:
                df[feature] = 3.0  # Default neutral value
        
        # Ensure tags column exists
        if 'tags' not in df.columns:
            df['tags'] = df.get('comment', '').apply(self._extract_tags_from_text)
        
        # Add sentiment scores using DistilBERT
        if 'comment' in df.columns:
            print("Analyzing sentiment with DistilBERT...")
            analyzer = SentimentAnalyzer()
            df['sentiment_score'] = analyzer.batch_analyze(df['comment'].fillna('').tolist())
        else:
            df['sentiment_score'] = 2.5  # Neutral default
        
        print("Feature preparation complete")
        return df
