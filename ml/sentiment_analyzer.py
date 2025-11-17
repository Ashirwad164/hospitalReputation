"""
Sentiment Analysis using DistilBERT
"""
from transformers import pipeline
import numpy as np
from config import SENTIMENT_MODEL

class SentimentAnalyzer:
    def __init__(self):
        """Initialize DistilBERT sentiment analyzer"""
        print("Loading DistilBERT model...")
        self.sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model=SENTIMENT_MODEL,
            device=-1  # CPU
        )
        print("DistilBERT model loaded successfully")
    
    def analyze(self, text: str) -> float:
        """
        Analyze sentiment and return normalized score (0-5)
        
        Args:
            text: Feedback text
            
        Returns:
            Sentiment score normalized to 0-5 scale
        """
        if not text or len(text.strip()) == 0:
            return 2.5  # Neutral default
        
        try:
            # Split text into sentences for better mixed sentiment handling
            sentences = [s.strip() for s in text.replace('!', '.').replace('?', '.').split('.') if s.strip()]
            
            if not sentences:
                return 2.5
            
            # Analyze each sentence
            sentence_scores = []
            for sentence in sentences[:10]:  # Limit to first 10 sentences
                if len(sentence) > 5:  # Skip very short sentences
                    result = self.sentiment_pipeline(sentence[:512])[0]
                    label = result['label']
                    confidence = result['score']
                    
                    # Convert to 0-5 scale
                    if label == 'POSITIVE':
                        # Positive: 2.5 to 5.0
                        score = 2.5 + (confidence * 2.5)
                    else:
                        # Negative: 0.0 to 2.5
                        score = 2.5 - (confidence * 2.5)
                    
                    sentence_scores.append(score)
            
            # Average sentiment across sentences
            if sentence_scores:
                avg_score = sum(sentence_scores) / len(sentence_scores)
                return round(avg_score, 2)
            else:
                return 2.5
        
        except Exception as e:
            print(f"Sentiment analysis error: {e}")
            return 2.5  # Neutral fallback
    
    def batch_analyze(self, texts: list) -> np.ndarray:
        """
        Analyze multiple texts
        
        Args:
            texts: List of feedback texts
            
        Returns:
            Array of sentiment scores
        """
        scores = []
        for text in texts:
            scores.append(self.analyze(text))
        return np.array(scores)
