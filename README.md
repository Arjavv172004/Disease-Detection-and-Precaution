# 🏥 AI Disease Diagnosis System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3+-green.svg)](https://flask.palletsprojects.com/)
[![NLTK](https://img.shields.io/badge/NLTK-3.8+-orange.svg)](https://www.nltk.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-red.svg)](https://scikit-learn.org/)

A sophisticated NLP-based web application that analyzes user-described symptoms and provides intelligent disease predictions with confidence scores and precautionary recommendations.

## 🌟 Live Demo

**🔗 [View Live Application](https://github.com/Arjavv172004/Disease-Detection-and-Precaution)**

## 📋 Project Overview

This project demonstrates advanced Natural Language Processing techniques for medical symptom analysis and disease prediction. Built as part of an NLP course assignment, it showcases real-world application of text processing, machine learning, and web development.

## 🚀 Features

- **Natural Language Processing**: Advanced text preprocessing, tokenization, and symptom extraction
- **Intelligent Matching**: TF-IDF vectorization and cosine similarity for symptom-disease matching
- **Confidence Scoring**: Multi-factor confidence calculation based on symptom overlap and coverage
- **Professional UI**: Modern, responsive design with smooth animations and excellent UX
- **Real-time Analysis**: Instant symptom analysis with loading states and progress indicators
- **Comprehensive Results**: Detailed disease predictions with matched symptoms and precautions

## 🛠️ Technology Stack

### Backend
- **Flask**: Lightweight Python web framework
- **NLTK**: Natural Language Processing toolkit
- **scikit-learn**: Machine learning library for TF-IDF and similarity calculations
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing

### Frontend
- **HTML5/CSS3**: Modern web standards with CSS Grid and Flexbox
- **JavaScript (ES6+)**: Vanilla JavaScript for dynamic interactions
- **Font Awesome**: Professional icon library
- **Google Fonts**: Inter font family for typography

### NLP Techniques Used
- Text preprocessing and normalization
- Stop word removal and lemmatization
- TF-IDF vectorization
- Cosine similarity for symptom matching
- Jaccard similarity for disease scoring
- Confidence scoring algorithms

## 📊 Dataset Information

The system uses two CSV datasets:

1. **DiseaseAndSymptoms.csv**: Contains disease-symptom mappings
   - 41 unique diseases
   - Up to 17 symptoms per disease
   - 4,922 total symptom entries

2. **Disease_precaution.csv**: Contains disease-precaution mappings
   - 41 diseases with precautionary measures
   - Up to 4 precautions per disease

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Arjavv172004/Disease-Detection-and-Precaution.git
cd Disease-Detection-and-Precaution
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
# Option 1: Using the run script (recommended)
python run.py

# Option 2: Direct execution
python app.py
```

### Step 4: Access the Application
Open your web browser and navigate to:
```
http://localhost:5003
```

## 🌐 Deployment Options

### Local Development
The application runs locally on `http://localhost:5003` for development and testing.

### Cloud Deployment
This application can be deployed on various cloud platforms:

#### Heroku Deployment
1. Create a `Procfile`:
   ```
   web: python app.py
   ```
2. Set environment variables
3. Deploy using Heroku CLI

#### AWS/GCP/Azure
- Use containerization with Docker
- Deploy on cloud compute instances
- Configure load balancers for production use

### GitHub Pages (Static Frontend)
The frontend can be deployed on GitHub Pages, while the backend can be hosted separately.

## 🎯 How It Works

### 1. Text Preprocessing
- Converts input to lowercase
- Removes punctuation and special characters
- Tokenizes the text into individual words
- Removes stop words and applies lemmatization

### 2. Symptom Extraction
- Matches user input against known symptoms in the dataset
- Uses fuzzy matching for partial matches
- Handles synonyms and variations in symptom descriptions

### 3. Disease Prediction
- Calculates Jaccard similarity between matched symptoms and disease symptoms
- Computes symptom coverage percentage
- Applies weighted scoring algorithm for final confidence

### 4. Confidence Scoring
- **High Confidence (70%+)**: Strong symptom matches with good coverage
- **Medium Confidence (40-69%)**: Moderate matches with partial coverage
- **Low Confidence (<40%)**: Weak matches requiring professional consultation

## 📱 User Interface Features

### Input Section
- Large, intuitive text area for symptom description
- Placeholder text with examples
- Real-time validation and feedback

### Analysis Process
- Animated loading spinner during processing
- Progress indicators and status messages
- Smooth transitions between states

### Results Display
- **Matched Symptoms**: Visual tags showing recognized symptoms
- **Disease Predictions**: Cards with confidence scores and statistics
- **Precautions**: Detailed precautionary measures for each disease
- **Responsive Design**: Optimized for desktop, tablet, and mobile

## 🔧 API Endpoints

### POST /api/predict
Analyzes symptoms and returns disease predictions.

**Request Body:**
```json
{
    "symptoms": "I have been experiencing headaches for the past 3 days"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Found 3 matching symptoms. Here are the possible conditions:",
    "matched_symptoms": ["headache", "fever", "body_ache"],
    "predictions": [
        {
            "disease": "Common Cold",
            "confidence": 85.2,
            "matched_symptoms_count": 3,
            "total_symptoms_count": 5,
            "coverage_percentage": 60.0,
            "precautions": ["drink vitamin c rich drinks", "take vapour", "avoid cold food"]
        }
    ]
}
```

### GET /api/health
Health check endpoint for system status.

## 🎨 Design Philosophy

### User Experience
- **Intuitive**: Clear, simple interface that guides users naturally
- **Accessible**: High contrast, readable fonts, and keyboard navigation
- **Responsive**: Seamless experience across all device sizes
- **Professional**: Medical-grade appearance with trustworthy design

### Visual Design
- **Modern Gradient**: Purple-blue gradient background for visual appeal
- **Card-based Layout**: Clean, organized information presentation
- **Smooth Animations**: Subtle transitions and hover effects
- **Color Psychology**: Green for confidence, blue for trust, red for warnings

## 📈 Performance Optimizations

- **Efficient Data Structures**: Optimized symptom-disease mappings
- **Caching**: TF-IDF matrix precomputed for faster responses
- **Lazy Loading**: Components loaded only when needed
- **Minimal Dependencies**: Lightweight libraries for faster loading

## 🔒 Security & Privacy

- **No Data Storage**: User inputs are not stored or logged
- **Local Processing**: All analysis happens on the server
- **Input Validation**: Comprehensive input sanitization
- **Error Handling**: Graceful error handling without exposing internals

## 🧪 Testing

### Manual Testing Scenarios
1. **Basic Symptoms**: "headache", "fever", "cough"
2. **Complex Descriptions**: "I have been experiencing severe headaches for the past week"
3. **Multiple Symptoms**: "headache, fever, body aches, and nausea"
4. **Edge Cases**: Empty input, very long text, special characters

### Expected Behaviors
- Accurate symptom recognition
- Appropriate confidence scores
- Relevant disease predictions
- Helpful precaution recommendations

## 🚀 Future Enhancements

### Planned Features
- **Symptom Severity**: Include severity levels in analysis
- **Medical History**: Consider user's medical background
- **Drug Interactions**: Check for potential medication conflicts
- **Multi-language Support**: Support for multiple languages
- **Mobile App**: Native mobile application
- **Integration**: Connect with healthcare providers

### Technical Improvements
- **Machine Learning**: Implement more sophisticated ML models
- **Real-time Updates**: Live symptom database updates
- **Performance**: Further optimization for larger datasets
- **Analytics**: User interaction analytics and insights

## 📚 Educational Value

This project demonstrates several important NLP concepts:

1. **Text Preprocessing**: Tokenization, normalization, and cleaning
2. **Feature Extraction**: TF-IDF vectorization and similarity metrics
3. **Classification**: Multi-class disease prediction
4. **Confidence Estimation**: Uncertainty quantification in predictions
5. **Web Integration**: Building NLP applications for end users

## ⚠️ Important Disclaimer

**This application is for educational and informational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.**

## 📞 Support

For questions, issues, or contributions:
- Create an issue in the GitHub repository
- Contact during lab hours for project guidance
- Review the code documentation for technical details

## 📄 License

This project is created for educational purposes as part of the Natural Language Processing course requirements.

---

**Built with ❤️ for NLP Education**
