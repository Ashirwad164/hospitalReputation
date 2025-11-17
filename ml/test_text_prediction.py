"""
Test script for text-based rating prediction
"""
import requests
import json

BASE_URL = "http://localhost:5001"

def test_text_prediction():
    """Test the predict-from-text endpoint"""
    print("\n" + "="*60)
    print("Testing Text-Based Rating Prediction")
    print("="*60)
    
    test_cases = [
        {
            "name": "Excellent Hospital",
            "comment": "Excellent hospital with very clean facilities and helpful staff. Modern equipment and reasonable prices. Doctors are always available."
        },
        {
            "name": "Poor Hospital",
            "comment": "Terrible experience. Very dirty hospital with rude staff. Long waiting times and outdated equipment. Way too expensive."
        },
        {
            "name": "Mixed Review",
            "comment": "The doctors are good and equipment is modern, but the staff could be more polite. Waiting time was a bit long but affordable prices."
        },
        {
            "name": "Clean but Expensive",
            "comment": "Very clean hospital with good amenities. However, it's quite expensive and not affordable for everyone."
        },
        {
            "name": "Affordable but Basic",
            "comment": "Affordable hospital with reasonable prices. Basic facilities but staff is helpful. Could use better equipment."
        }
    ]
    
    for test_case in test_cases:
        print(f"\n{'='*60}")
        print(f"Test: {test_case['name']}")
        print(f"{'='*60}")
        print(f"\nComment: \"{test_case['comment']}\"")
        
        try:
            response = requests.post(
                f"{BASE_URL}/predict-from-text",
                json={"comment": test_case['comment']}
            )
            
            if response.status_code == 200:
                predictions = response.json()
                print(f"\n✓ AI Predicted Ratings:")
                print(f"  Cleanliness:    {predictions['cleanliness']}/5")
                print(f"  Staff Behavior: {predictions['staffBehavior']}/5")
                print(f"  Availability:   {predictions['availability']}/5")
                print(f"  Equipment:      {predictions['equipment']}/5")
                print(f"  Amenities:      {predictions['amenities']}/5")
                print(f"  Affordability:  {predictions['affordability']}/5")
                print(f"  Sentiment:      {predictions['sentiment_score']}/5")
            else:
                print(f"\n✗ Error: {response.status_code}")
                print(response.text)
        
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    print("\n" + "="*60)
    print("✓ All tests completed")
    print("="*60)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("TEXT-BASED RATING PREDICTION TEST")
    print("="*60)
    print("\nThis tests the AI's ability to predict ratings from")
    print("comment text alone, without manual slider adjustments.")
    
    try:
        test_text_prediction()
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to ML service")
        print("Please start the service with: python app_advanced.py")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
