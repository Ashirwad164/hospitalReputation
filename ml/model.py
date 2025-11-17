"""
ML Model for Hospital Rating Prediction
Uses weighted average formula for rating calculation
"""

def calculate_rating(cleanliness, staff_behavior, availability, equipment, amenities, affordability):
    """
    Calculate hospital rating using weighted average
    
    Weights:
    - Cleanliness: 25%
    - Staff Behavior: 20%
    - Availability: 15%
    - Equipment: 15%
    - Amenities: 15%
    - Affordability: 10%
    """
    rating = (
        0.25 * cleanliness +
        0.2 * staff_behavior +
        0.15 * availability +
        0.15 * equipment +
        0.15 * amenities +
        0.1 * affordability
    )
    
    # Round to 1 decimal place
    return round(rating, 1)

