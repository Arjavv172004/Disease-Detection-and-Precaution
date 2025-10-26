#!/usr/bin/env python3
"""
AI Disease Diagnosis System - Launch Script
Run this script to start the web application
"""

import os
import sys
import subprocess

def check_requirements():
    """Check if all required packages are installed"""
    try:
        import flask
        import pandas
        import numpy
        import sklearn
        import nltk
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def download_nltk_data():
    """Download required NLTK data"""
    try:
        import nltk
        print("📥 Downloading NLTK data...")
        
        # Download required NLTK data
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)
        
        print("✅ NLTK data downloaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error downloading NLTK data: {e}")
        return False

def check_data_files():
    """Check if required data files exist"""
    required_files = ['DiseaseAndSymptoms.csv', 'Disease_precaution.csv']
    
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ Required data file not found: {file}")
            return False
    
    print("✅ All required data files found")
    return True

def main():
    """Main function to launch the application"""
    print("🏥 AI Disease Diagnosis System")
    print("=" * 40)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check data files
    if not check_data_files():
        sys.exit(1)
    
    # Download NLTK data
    if not download_nltk_data():
        sys.exit(1)
    
    print("\n🚀 Starting the application...")
    print("📱 Open your browser and go to: http://localhost:5003")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 40)
    
    # Start the Flask application
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5003)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
