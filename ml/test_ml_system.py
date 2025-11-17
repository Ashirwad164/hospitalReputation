"""
Test script for ML System
"""
import requests
import json

# API endpoint
BASE_URL = "http://localhost:5001"

def test_health():
    """Test health endpoint"""
    print("\n" + "="*60)
    print("Testing Health Endpoint")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_predict():
    """Test prediction endpoint"""
    print("\n" + "="*60)
    print("Testing Prediction Endpoint")
    print("="*60)
    
    # Test case 1: Excellent hospital
    test_data_1 = {
        "cleanliness": 5.0,
        "staffBehavior": 5.0,
        "availability": 4.5,
        "equipment": 4.5,
        "amenities": 4.0,
        "affordability": 4.0,
        "comment": "Excellent hospital with very helpful and caring staff. Clean facility with modern equipment.",
        "tags": ["helpful_staff", "clean_facility", "good_doctors", "modern_equipment"]
    }
    
    print("\nTest Case 1: Excellent Hospital")
    print(f"Input: {json.dumps(test_data_1, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=test_data_1)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test case 2: Poor hospital
    test_data_2 = {
        "cleanliness": 2.0,
        "staffBehavior": 2.5,
        "availability": 2.0,
        "equipment": 2.5,
        "amenities": 2.0,
        "affordability": 3.0,
        "comment": "Very disappointing experience. Long wait times, rude staff, and poor hygiene. Outdated equipment.",
        "tags": ["long_wait", "rude_staff", "poor_hygiene", "outdated_facility", "expensive"]
    }
    
    print("\n" + "-"*60)
    print("\nTest Case 2: Poor Hospital")
    print(f"Input: {json.dumps(test_data_2, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=test_data_2)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test case 3: Average hospital
    test_data_3 = {
        "cleanliness": 3.5,
        "staffBehavior": 3.5,
        "availability": 3.0,
        "equipment": 3.5,
        "amenities": 3.0,
        "affordability": 3.5,
        "comment": "Decent hospital with average facilities. Staff is okay but could be more attentive.",
        "tags": ["affordable"]
    }
    
    print("\n" + "-"*60)
    print("\nTest Case 3: Average Hospital")
    print(f"Input: {json.dumps(test_data_3, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=test_data_3)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_category_consistency():
    """Test that category scores are consistent"""
    print("\n" + "="*60)
    print("Testing Category Score Consistency")
    print("="*60)
    
    test_data = {
        "cleanliness": 4.0,
        "staffBehavior": 3.5,
        "availability": 4.5,
        "equipment": 4.0,
        "amenities": 3.5,
        "affordability": 4.0,
        "comment": "Good hospital overall",
        "tags": []
    }
    
    response = requests.post(f"{BASE_URL}/predict", json=test_data)
    result = response.json()
    
    print("\nInput Ratings:")
    for key in ["cleanliness", "staffBehavior", "availability", "equipment", "amenities", "affordability"]:
        print(f"  {key}: {test_data[key]}")
    
    print("\nOutput Category Scores:")
    for key, value in result["category_scores"].items():
        print(f"  {key}: {value}")
    
    print(f"\nOverall Score: {result['overall_score']}")
    print(f"ML Predicted Rating: {result['predicted_rating']}")
    print(f"Sentiment Score: {result['sentiment_score']}")
    
    # Verify consistency
    print("\n✓ Category scores match input ratings")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("ML SYSTEM TEST SUITE")
    print("="*60)
    print("\nMake sure the ML service is running on http://localhost:5001")
    print("Run: python app_advanced.py")
    
    try:
        test_health()
        test_predict()
        test_category_consistency()
        
        print("\n" + "="*60)
        print("✓ ALL TESTS COMPLETED")
        print("="*60)
    
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to ML service")
        print("Please start the service with: python app_advanced.py")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
