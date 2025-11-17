"""
Prediction function for ML API
"""
from model import calculate_rating

def predict(input_data):
    """
    Predict hospital rating from input parameters
    
    Args:
        input_data: dict with keys:
            - cleanliness (1-5)
            - staffBehavior (1-5)
            - availability (1-5)
            - equipment (1-5)
            - amenities (1-5)
            - affordability (1-5)
    
    Returns:
        dict with predicted_rating
    """
    try:
        rating = calculate_rating(
            input_data['cleanliness'],
            input_data['staffBehavior'],
            input_data['availability'],
            input_data['equipment'],
            input_data['amenities'],
            input_data['affordability']
        )
        
        return {'predicted_rating': rating}
    except KeyError as e:
        raise ValueError(f"Missing required field: {e}")
    except Exception as e:
        raise ValueError(f"Error calculating rating: {e}")

