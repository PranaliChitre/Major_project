import requests
import json
import uuid
from datetime import datetime

base_url = "http://localhost:5001/api/ml"

def test_save_analysis():
    print("Testing save-analysis...")
    
    session_id = f"test_session_{uuid.uuid4().hex[:8]}"
    
    predictions = [
        {
            "id": "P001",
            "prediction": 550.5,
            "confidence": 0.88,
            "input_data": {
                "product_id": "P001",
                "product_type": "Bottle",
                "Plastic_Type": "PET",
                "sale_amount": 120.0,
                "discount": 0.1
            }
        }
    ]
    
    explanations = [
        {
            "product_id": "P001",
            "product_type": "Bottle",
            "manufacturing_insights": ["High accuracy prediction", "Low inventory risk"],
            "supply_recommendations": ["Optimize plastic supply chain"]
        }
    ]
    
    payload = {
        "session_id": session_id,
        "file_name": "test_verification.csv",
        "predictions": predictions,
        "explanations": explanations
    }
    
    try:
        response = requests.post(f"{base_url}/save-analysis", json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return session_id if response.status_code == 200 else None
    except Exception as e:
        print(f"Error: {e}")
        return None

def test_recent_sessions():
    print("\nTesting recent-sessions...")
    try:
        response = requests.get(f"{base_url}/recent-sessions")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"Sessions count: {len(data.get('sessions', []))}")
        return data
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    sid = test_save_analysis()
    if sid:
        test_recent_sessions()
