"""
Complete Training Pipeline
"""
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

from config import TRAIN_SIZE, VAL_SIZE, TEST_SIZE, MODEL_PATH, PREPROCESSOR_PATH
from data_loader import DataLoader
from preprocessor import FeaturePreprocessor
from models import HospitalScoringModel, CategoryScorer

class TrainingPipeline:
    def __init__(self, csv_path='hospital.csv'):
        """
        Initialize training pipeline
        
        Args:
            csv_path: Path to training data CSV
        """
        self.csv_path = csv_path
        self.loader = DataLoader(use_mongodb=False)
        self.preprocessor = FeaturePreprocessor()
        self.models = {}
        self.results = {}
    
    def load_and_prepare_data(self):
        """Load and prepare dataset"""
        print("\n" + "="*60)
        print("STEP 1: DATA LOADING AND PREPARATION")
        print("="*60)
        
        # Load from CSV
        self.df = self.loader.load_from_csv(self.csv_path)
        
        # Prepare features (includes sentiment analysis)
        self.df = self.loader.prepare_features(self.df)
        
        print(f"\nDataset shape: {self.df.shape}")
        print(f"Features: {self.df.columns.tolist()}")
        
        return self.df
    
    def split_data(self):
        """Split data into train/val/test"""
        print("\n" + "="*60)
        print("STEP 2: TRAIN/VAL/TEST SPLIT")
        print("="*60)
        
        # Target variable
        y = self.df['overall_rating'].values
        
        # First split: train+val vs test
        train_val_df, test_df, y_train_val, y_test = train_test_split(
            self.df, y,
            test_size=TEST_SIZE,
            random_state=42
        )
        
        # Second split: train vs val
        val_ratio = VAL_SIZE / (TRAIN_SIZE + VAL_SIZE)
        train_df, val_df, y_train, y_val = train_test_split(
            train_val_df, y_train_val,
            test_size=val_ratio,
            random_state=42
        )
        
        print(f"Train set: {len(train_df)} samples ({TRAIN_SIZE*100:.0f}%)")
        print(f"Val set: {len(val_df)} samples ({VAL_SIZE*100:.0f}%)")
        print(f"Test set: {len(test_df)} samples ({TEST_SIZE*100:.0f}%)")
        
        self.train_df = train_df
        self.val_df = val_df
        self.test_df = test_df
        self.y_train = y_train
        self.y_val = y_val
        self.y_test = y_test
    
    def preprocess_features(self):
        """Fit preprocessor and transform data"""
        print("\n" + "="*60)
        print("STEP 3: FEATURE PREPROCESSING")
        print("="*60)
        
        # Fit on training data
        self.X_train = self.preprocessor.fit_transform(self.train_df)
        
        # Transform val and test
        self.X_val = self.preprocessor.transform(self.val_df)
        self.X_test = self.preprocessor.transform(self.test_df)
        
        feature_names = self.preprocessor.get_feature_names()
        print(f"Total features after preprocessing: {self.X_train.shape[1]}")
        print(f"Feature names: {feature_names}")
    
    def train_models(self):
        """Train both models and compare"""
        print("\n" + "="*60)
        print("STEP 4: MODEL TRAINING")
        print("="*60)
        
        model_types = ['linear', 'xgboost']
        
        for model_type in model_types:
            print(f"\n--- Training {model_type.upper()} ---")
            
            model = HospitalScoringModel(model_type=model_type)
            model.train(self.X_train, self.y_train)
            
            # Evaluate on validation set
            val_metrics = model.evaluate(self.X_val, self.y_val)
            
            print(f"Validation Metrics:")
            print(f"  RMSE: {val_metrics['rmse']:.4f}")
            print(f"  MAE:  {val_metrics['mae']:.4f}")
            print(f"  R²:   {val_metrics['r2']:.4f}")
            
            self.models[model_type] = model
            self.results[model_type] = val_metrics
    
    def select_best_model(self):
        """Select best model based on validation RMSE"""
        print("\n" + "="*60)
        print("STEP 5: MODEL SELECTION")
        print("="*60)
        
        best_model_name = min(self.results, key=lambda x: self.results[x]['rmse'])
        self.best_model = self.models[best_model_name]
        self.best_model_name = best_model_name
        
        print(f"\nBest Model: {best_model_name.upper()}")
        print(f"Validation RMSE: {self.results[best_model_name]['rmse']:.4f}")
        
        return self.best_model
    
    def evaluate_on_test(self):
        """Final evaluation on test set"""
        print("\n" + "="*60)
        print("STEP 6: TEST SET EVALUATION")
        print("="*60)
        
        test_metrics = self.best_model.evaluate(self.X_test, self.y_test)
        
        print(f"\nTest Set Performance ({self.best_model_name.upper()}):")
        print(f"  RMSE: {test_metrics['rmse']:.4f}")
        print(f"  MAE:  {test_metrics['mae']:.4f}")
        print(f"  R²:   {test_metrics['r2']:.4f}")
        
        self.test_metrics = test_metrics
        
        return test_metrics
    
    def analyze_feature_importance(self):
        """Analyze and display feature importance"""
        print("\n" + "="*60)
        print("STEP 7: FEATURE IMPORTANCE ANALYSIS")
        print("="*60)
        
        feature_names = self.preprocessor.get_feature_names()
        importances = self.best_model.get_feature_importance(feature_names)
        
        # Sort by importance
        sorted_features = sorted(importances.items(), key=lambda x: abs(x[1]), reverse=True)
        
        print("\nTop 10 Most Important Features:")
        for i, (feature, importance) in enumerate(sorted_features[:10], 1):
            print(f"{i:2d}. {feature:25s}: {importance:.4f}")
        
        self.feature_importances = importances
    
    def save_artifacts(self):
        """Save model and preprocessor"""
        print("\n" + "="*60)
        print("STEP 8: SAVING MODEL ARTIFACTS")
        print("="*60)
        
        # Create models directory
        os.makedirs('models', exist_ok=True)
        
        # Save best model
        self.best_model.save(MODEL_PATH)
        
        # Save preprocessor
        self.preprocessor.save(PREPROCESSOR_PATH)
        
        print("\nAll artifacts saved successfully!")
    
    def generate_report(self):
        """Generate final training report"""
        print("\n" + "="*60)
        print("TRAINING REPORT")
        print("="*60)
        
        print(f"\nDataset: {self.csv_path}")
        print(f"Total samples: {len(self.df)}")
        print(f"Train/Val/Test: {len(self.train_df)}/{len(self.val_df)}/{len(self.test_df)}")
        
        print(f"\nModel Comparison:")
        for model_name, metrics in self.results.items():
            print(f"\n{model_name.upper()}:")
            print(f"  RMSE: {metrics['rmse']:.4f}")
            print(f"  MAE:  {metrics['mae']:.4f}")
            print(f"  R²:   {metrics['r2']:.4f}")
        
        print(f"\n✓ Selected Model: {self.best_model_name.upper()}")
        print(f"\nTest Set Performance:")
        print(f"  RMSE: {self.test_metrics['rmse']:.4f}")
        print(f"  MAE:  {self.test_metrics['mae']:.4f}")
        print(f"  R²:   {self.test_metrics['r2']:.4f}")
        
        print("\n" + "="*60)
        print("✓ ML SCORING SYSTEM READY FOR DEPLOYMENT")
        print("="*60)
    
    def run_full_pipeline(self):
        """Execute complete training pipeline"""
        self.load_and_prepare_data()
        self.split_data()
        self.preprocess_features()
        self.train_models()
        self.select_best_model()
        self.evaluate_on_test()
        self.analyze_feature_importance()
        self.save_artifacts()
        self.generate_report()


if __name__ == "__main__":
    pipeline = TrainingPipeline(csv_path='../hospital.csv')
    pipeline.run_full_pipeline()
