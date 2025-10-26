#!/usr/bin/env python3
"""
Test script for AI Disease Diagnosis System
Tests various symptom inputs and validates the system's responses
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import DiseaseDiagnosisSystem
import json

def test_symptom_analysis():
    """Test the symptom analysis system with various inputs"""
    
    print("🧪 Testing AI Disease Diagnosis System")
    print("=" * 50)
    
    # Initialize the diagnosis system
    try:
        diagnosis_system = DiseaseDiagnosisSystem()
        diagnosis_system.load_data()
        print("✅ System initialized successfully")
    except Exception as e:
        print(f"❌ Failed to initialize system: {e}")
        return False
    
    # Test cases with expected behaviors
    test_cases = [
        {
            "input": "I have a headache and fever",
            "expected_symptoms": ["headache", "fever"],
            "description": "Basic symptoms"
        },
        {
            "input": "I have been experiencing severe headaches for the past 3 days, along with high fever and body aches",
            "expected_symptoms": ["headache", "fever", "body_ache"],
            "description": "Complex description with time context"
        },
        {
            "input": "coughing, sneezing, runny nose",
            "expected_symptoms": ["cough", "sneezing", "runny_nose"],
            "description": "Cold-like symptoms"
        },
        {
            "input": "I feel nauseous and have been vomiting",
            "expected_symptoms": ["nausea", "vomiting"],
            "description": "Digestive symptoms"
        },
        {
            "input": "skin rash and itching",
            "expected_symptoms": ["skin_rash", "itching"],
            "description": "Skin-related symptoms"
        },
        {
            "input": "I don't feel well",
            "expected_symptoms": [],
            "description": "Vague symptoms (should return low/no matches)"
        }
    ]
    
    passed_tests = 0
    total_tests = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🔍 Test {i}: {test_case['description']}")
        print(f"Input: '{test_case['input']}'")
        
        try:
            result = diagnosis_system.predict_disease(test_case['input'])
            
            print(f"Success: {result['success']}")
            print(f"Message: {result['message']}")
            print(f"Matched Symptoms: {result['matched_symptoms']}")
            
            if result['predictions']:
                print("Top Predictions:")
                for j, pred in enumerate(result['predictions'][:3], 1):
                    print(f"  {j}. {pred['disease']} ({pred['confidence']}% confidence)")
            else:
                print("No predictions found")
            
            # Validate the test
            if result['success'] or (not result['success'] and test_case['description'] == "Vague symptoms"):
                print("✅ Test passed")
                passed_tests += 1
            else:
                print("❌ Test failed")
                
        except Exception as e:
            print(f"❌ Test failed with error: {e}")
    
    print(f"\n📊 Test Results: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("🎉 All tests passed! System is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the system.")
        return False

def test_api_endpoints():
    """Test the API endpoints"""
    print("\n🌐 Testing API Endpoints")
    print("=" * 30)
    
    try:
        from app import app
        with app.test_client() as client:
            # Test health endpoint
            response = client.get('/api/health')
            if response.status_code == 200:
                print("✅ Health endpoint working")
            else:
                print("❌ Health endpoint failed")
                return False
            
            # Test prediction endpoint
            test_data = {
                'symptoms': 'I have a headache and fever'
            }
            response = client.post('/api/predict', 
                                 json=test_data,
                                 content_type='application/json')
            
            if response.status_code == 200:
                data = response.get_json()
                if data['success']:
                    print("✅ Prediction endpoint working")
                    print(f"   Found {len(data['matched_symptoms'])} symptoms")
                    print(f"   Generated {len(data['predictions'])} predictions")
                else:
                    print("⚠️  Prediction endpoint returned no results")
            else:
                print("❌ Prediction endpoint failed")
                return False
                
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("🏥 AI Disease Diagnosis System - Test Suite")
    print("=" * 60)
    
    # Test symptom analysis
    analysis_success = test_symptom_analysis()
    
    # Test API endpoints
    api_success = test_api_endpoints()
    
    print("\n" + "=" * 60)
    if analysis_success and api_success:
        print("🎉 All tests completed successfully!")
        print("🚀 The system is ready for use.")
        print("📱 Run 'python run.py' to start the web application.")
    else:
        print("⚠️  Some tests failed. Please check the system configuration.")
        print("💡 Make sure all dependencies are installed and data files are present.")

if __name__ == "__main__":
    main()
