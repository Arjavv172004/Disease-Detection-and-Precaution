from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
import numpy as np
import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import LabelEncoder
import pickle
import os
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import warnings
warnings.filterwarnings('ignore')

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

app = Flask(__name__)
CORS(app)

class DiseaseDiagnosisSystem:
    def __init__(self):
        self.symptoms_df = None
        self.precaution_df = None
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.symptom_similarity_matrix = None
        self.disease_symptoms_dict = {}
        self.disease_precautions_dict = {}
        
    def load_data(self):
        """Load and preprocess the datasets"""
        try:
            # Load datasets
            self.symptoms_df = pd.read_csv('DiseaseAndSymptoms.csv', header=None)
            self.precaution_df = pd.read_csv('Disease_precaution.csv')
            
            # Set column names for symptoms dataset
            symptom_columns = ['Disease'] + [f'Symptom_{i}' for i in range(1, 18)]
            self.symptoms_df.columns = symptom_columns
            
            # Remove empty rows
            self.symptoms_df = self.symptoms_df.dropna(subset=['Disease'])
            self.precaution_df = self.precaution_df.dropna(subset=['Disease'])
            
            # Clean and preprocess symptoms data
            self.symptoms_df = self.symptoms_df.fillna('')
            
            # Create disease-symptoms mapping
            for _, row in self.symptoms_df.iterrows():
                disease = row['Disease'].strip()
                symptoms = []
                for col in self.symptoms_df.columns[1:]:  # Skip Disease column
                    symptom = str(row[col]).strip()
                    if symptom and symptom != 'nan':
                        symptoms.append(symptom)
                
                if disease not in self.disease_symptoms_dict:
                    self.disease_symptoms_dict[disease] = []
                self.disease_symptoms_dict[disease].extend(symptoms)
            
            # Create disease-precautions mapping
            for _, row in self.precaution_df.iterrows():
                disease = row['Disease'].strip()
                precautions = []
                for col in self.precaution_df.columns[1:]:  # Skip Disease column
                    precaution = str(row[col]).strip()
                    if precaution and precaution != 'nan':
                        precautions.append(precaution)
                
                self.disease_precautions_dict[disease] = precautions
            
            # Create symptom corpus for vectorization
            symptom_corpus = []
            for disease, symptoms in self.disease_symptoms_dict.items():
                symptom_text = ' '.join(symptoms)
                symptom_corpus.append(symptom_text)
            
            # Fit TF-IDF vectorizer
            self.symptom_similarity_matrix = self.vectorizer.fit_transform(symptom_corpus)
            
            print(f"Loaded {len(self.disease_symptoms_dict)} diseases")
            print(f"Loaded {len(self.disease_precautions_dict)} diseases with precautions")
            
        except Exception as e:
            print(f"Error loading data: {e}")
            raise e
    
    def preprocess_text(self, text):
        """Preprocess input text"""
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        processed_tokens = []
        for token in tokens:
            if token not in self.stop_words and len(token) > 2:
                lemmatized = self.lemmatizer.lemmatize(token)
                processed_tokens.append(lemmatized)
        
        return ' '.join(processed_tokens)
    
    def extract_symptoms_from_text(self, user_text):
        """Extract potential symptoms from user input"""
        processed_text = self.preprocess_text(user_text)
        
        # Get all unique symptoms from dataset
        all_symptoms = set()
        for symptoms in self.disease_symptoms_dict.values():
            all_symptoms.update(symptoms)
        
        # Create symptom variations mapping
        symptom_variations = {
            'headache': ['headache', 'head pain', 'head ache', 'migraine', 'head hurt'],
            'fever': ['fever', 'high temperature', 'temperature', 'hot', 'burning'],
            'cough': ['cough', 'coughing', 'hack', 'hacking'],
            'sneezing': ['sneezing', 'sneeze', 'sneezes'],
            'runny_nose': ['runny nose', 'runny', 'nasal discharge', 'nose running'],
            'nausea': ['nausea', 'nauseous', 'queasy', 'sick feeling'],
            'vomiting': ['vomiting', 'vomit', 'throwing up', 'puking'],
            'diarrhea': ['diarrhea', 'diarrhoea', 'loose stool', 'watery stool'],
            'fatigue': ['fatigue', 'tired', 'exhausted', 'weak', 'lethargy'],
            'dizziness': ['dizziness', 'dizzy', 'lightheaded', 'vertigo'],
            'chest_pain': ['chest pain', 'chest ache', 'chest hurt'],
            'back_pain': ['back pain', 'back ache', 'back hurt'],
            'stomach_pain': ['stomach pain', 'stomach ache', 'abdominal pain', 'belly pain'],
            'joint_pain': ['joint pain', 'joint ache', 'arthritis', 'joint hurt'],
            'muscle_pain': ['muscle pain', 'muscle ache', 'muscle hurt', 'body ache'],
            'skin_rash': ['skin rash', 'rash', 'skin irritation', 'skin problem'],
            'itching': ['itching', 'itch', 'itchy', 'pruritus'],
            'swelling': ['swelling', 'swollen', 'inflammation', 'puffiness'],
            'shortness_of_breath': ['shortness of breath', 'breathing difficulty', 'breathless', 'dyspnea'],
            'rapid_heartbeat': ['rapid heartbeat', 'fast heart', 'palpitations', 'heart racing'],
            'weight_loss': ['weight loss', 'losing weight', 'unintended weight loss'],
            'weight_gain': ['weight gain', 'gaining weight', 'unintended weight gain'],
            'loss_of_appetite': ['loss of appetite', 'no appetite', 'not hungry'],
            'insomnia': ['insomnia', 'sleeplessness', 'trouble sleeping', 'cant sleep'],
            'anxiety': ['anxiety', 'anxious', 'worried', 'nervous'],
            'depression': ['depression', 'depressed', 'sad', 'low mood'],
            'memory_loss': ['memory loss', 'forgetful', 'memory problems', 'dementia'],
            'blurred_vision': ['blurred vision', 'blurry vision', 'vision problems'],
            'hearing_loss': ['hearing loss', 'deaf', 'hearing problems'],
            'constipation': ['constipation', 'constipated', 'hard stool', 'difficulty passing stool'],
            'frequent_urination': ['frequent urination', 'urinating often', 'pee often'],
            'painful_urination': ['painful urination', 'pain when urinating', 'burning urination'],
            'blood_in_urine': ['blood in urine', 'bloody urine', 'hematuria'],
            'blood_in_stool': ['blood in stool', 'bloody stool', 'rectal bleeding'],
            'night_sweats': ['night sweats', 'sweating at night', 'nocturnal sweating'],
            'chills': ['chills', 'shivering', 'cold', 'shaking'],
            'sore_throat': ['sore throat', 'throat pain', 'throat hurt'],
            'congestion': ['congestion', 'stuffy nose', 'nasal congestion'],
            'wheezing': ['wheezing', 'wheeze', 'breathing sound'],
            'hoarseness': ['hoarseness', 'hoarse voice', 'voice change'],
            'dry_mouth': ['dry mouth', 'mouth dry', 'xerostomia'],
            'excessive_thirst': ['excessive thirst', 'very thirsty', 'polydipsia'],
            'excessive_hunger': ['excessive hunger', 'very hungry', 'polyphagia'],
            'numbness': ['numbness', 'numb', 'tingling', 'paresthesia'],
            'weakness': ['weakness', 'weak', 'muscle weakness', 'strength loss'],
            'tremor': ['tremor', 'shaking', 'trembling', 'shaky'],
            'seizure': ['seizure', 'convulsion', 'fit', 'epilepsy'],
            'confusion': ['confusion', 'confused', 'disorientation', 'mental fog'],
            'irritability': ['irritability', 'irritable', 'moody', 'cranky'],
            'mood_swings': ['mood swings', 'mood changes', 'emotional changes'],
            'hair_loss': ['hair loss', 'baldness', 'alopecia', 'thinning hair'],
            'dry_skin': ['dry skin', 'skin dry', 'xerosis'],
            'acne': ['acne', 'pimples', 'zits', 'breakouts'],
            'bruising': ['bruising', 'bruises', 'easy bruising'],
            'bleeding': ['bleeding', 'blood', 'hemorrhage'],
            'pale_skin': ['pale skin', 'pallor', 'pale complexion'],
            'yellow_skin': ['yellow skin', 'jaundice', 'yellowing'],
            'red_eyes': ['red eyes', 'bloodshot eyes', 'eye redness'],
            'watery_eyes': ['watery eyes', 'tearing', 'eye watering'],
            'dry_eyes': ['dry eyes', 'eye dryness', 'burning eyes'],
            'sensitivity_to_light': ['sensitivity to light', 'light sensitive', 'photophobia'],
            'ringing_in_ears': ['ringing in ears', 'tinnitus', 'ear ringing'],
            'ear_pain': ['ear pain', 'ear ache', 'ear hurt'],
            'tooth_pain': ['tooth pain', 'tooth ache', 'dental pain'],
            'gum_bleeding': ['gum bleeding', 'bleeding gums', 'gingival bleeding'],
            'bad_breath': ['bad breath', 'halitosis', 'mouth odor'],
            'mouth_sores': ['mouth sores', 'oral ulcers', 'mouth ulcers'],
            'swollen_lymph_nodes': ['swollen lymph nodes', 'swollen glands', 'lymphadenopathy'],
            'nightmares': ['nightmares', 'bad dreams', 'disturbing dreams'],
            'sleep_apnea': ['sleep apnea', 'snoring', 'breathing stops'],
            'restless_legs': ['restless legs', 'leg restlessness', 'RLS'],
            'hot_flashes': ['hot flashes', 'hot flushes', 'sudden heat'],
            'cold_hands': ['cold hands', 'cold feet', 'cold extremities'],
            'sweating': ['sweating', 'perspiration', 'sweat'],
            'dry_cough': ['dry cough', 'non productive cough'],
            'productive_cough': ['productive cough', 'cough with phlegm', 'wet cough'],
            'blood_in_sputum': ['blood in sputum', 'bloody cough', 'hemoptysis'],
            'chest_tightness': ['chest tightness', 'chest pressure', 'chest discomfort'],
            'heartburn': ['heartburn', 'acid reflux', 'GERD'],
            'indigestion': ['indigestion', 'dyspepsia', 'stomach upset'],
            'gas': ['gas', 'flatulence', 'bloating'],
            'belching': ['belching', 'burping', 'eructation'],
            'hiccups': ['hiccups', 'hiccoughs'],
            'loss_of_taste': ['loss of taste', 'taste problems', 'ageusia'],
            'loss_of_smell': ['loss of smell', 'smell problems', 'anosmia'],
            'metallic_taste': ['metallic taste', 'metal taste', 'bad taste'],
            'thirst': ['thirst', 'thirsty', 'dehydration'],
            'hunger': ['hunger', 'hungry', 'appetite'],
            'cravings': ['cravings', 'food cravings', 'specific cravings'],
            'food_aversion': ['food aversion', 'food dislike', 'food intolerance'],
            'nausea_after_eating': ['nausea after eating', 'sick after food', 'postprandial nausea'],
            'early_satiety': ['early satiety', 'full quickly', 'quick fullness'],
            'abdominal_bloating': ['abdominal bloating', 'stomach bloating', 'belly bloating'],
            'abdominal_cramping': ['abdominal cramping', 'stomach cramps', 'belly cramps'],
            'rectal_pain': ['rectal pain', 'anal pain', 'rectal discomfort'],
            'anal_itching': ['anal itching', 'rectal itching', 'perianal itching'],
            'vaginal_discharge': ['vaginal discharge', 'discharge', 'vaginal secretion'],
            'vaginal_itching': ['vaginal itching', 'vaginal irritation', 'vulvar itching'],
            'painful_intercourse': ['painful intercourse', 'dyspareunia', 'sex pain'],
            'irregular_periods': ['irregular periods', 'irregular menstruation', 'period problems'],
            'heavy_periods': ['heavy periods', 'heavy bleeding', 'menorrhagia'],
            'missed_periods': ['missed periods', 'no period', 'amenorrhea'],
            'breast_pain': ['breast pain', 'breast tenderness', 'mastalgia'],
            'breast_lump': ['breast lump', 'breast mass', 'breast swelling'],
            'nipple_discharge': ['nipple discharge', 'breast discharge', 'nipple secretion'],
            'testicular_pain': ['testicular pain', 'testicle pain', 'scrotal pain'],
            'testicular_swelling': ['testicular swelling', 'testicle swelling', 'scrotal swelling'],
            'erectile_dysfunction': ['erectile dysfunction', 'impotence', 'ED'],
            'low_libido': ['low libido', 'low sex drive', 'decreased libido'],
            'premature_ejaculation': ['premature ejaculation', 'early ejaculation', 'PE'],
            'infertility': ['infertility', 'inability to conceive', 'fertility problems'],
            'miscarriage': ['miscarriage', 'pregnancy loss', 'spontaneous abortion'],
            'morning_sickness': ['morning sickness', 'nausea during pregnancy', 'pregnancy nausea'],
            'pregnancy_complications': ['pregnancy complications', 'pregnancy problems', 'gestational issues'],
            'postpartum_depression': ['postpartum depression', 'baby blues', 'postnatal depression'],
            'menopause_symptoms': ['menopause symptoms', 'hot flashes', 'menopausal symptoms'],
            'andropause_symptoms': ['andropause symptoms', 'male menopause', 'low testosterone symptoms']
        }
        
        matched_symptoms = []
        user_words = processed_text.split()
        user_text_lower = user_text.lower()
        
        # First, check for exact symptom matches
        for symptom in all_symptoms:
            if symptom and symptom.strip():
                symptom_clean = symptom.lower().replace('_', ' ')
                
                # Direct text match
                if symptom_clean in user_text_lower:
                    matched_symptoms.append(symptom)
                    continue
                
                # Word-by-word matching
                symptom_words = symptom_clean.split()
                if len(symptom_words) == 1:
                    # Single word symptom
                    if symptom_words[0] in user_words:
                        matched_symptoms.append(symptom)
                else:
                    # Multi-word symptom - check if all words are present
                    if all(word in user_words for word in symptom_words):
                        matched_symptoms.append(symptom)
        
        # Second, check for symptom variations
        for symptom, variations in symptom_variations.items():
            for variation in variations:
                if variation in user_text_lower:
                    # Find the actual symptom in dataset that matches
                    for dataset_symptom in all_symptoms:
                        if dataset_symptom and symptom in dataset_symptom.lower():
                            matched_symptoms.append(dataset_symptom)
                            break
        
        # Third, fuzzy matching for common medical terms
        medical_terms = {
            'pain': ['pain', 'ache', 'hurt', 'sore', 'tender'],
            'fever': ['fever', 'temperature', 'hot', 'burning'],
            'cough': ['cough', 'hack'],
            'nausea': ['nausea', 'nauseous', 'queasy', 'sick'],
            'vomiting': ['vomit', 'throw up', 'puke'],
            'diarrhea': ['diarrhea', 'loose', 'watery'],
            'constipation': ['constipation', 'hard', 'difficulty'],
            'fatigue': ['tired', 'exhausted', 'weak', 'lethargy'],
            'dizziness': ['dizzy', 'lightheaded', 'vertigo'],
            'headache': ['headache', 'head pain', 'migraine'],
            'rash': ['rash', 'irritation', 'skin problem'],
            'swelling': ['swelling', 'swollen', 'puffiness'],
            'bleeding': ['bleeding', 'blood'],
            'shortness': ['shortness', 'breathing', 'breathless'],
            'chest': ['chest', 'heart'],
            'stomach': ['stomach', 'belly', 'abdominal'],
            'back': ['back', 'spine'],
            'joint': ['joint', 'arthritis'],
            'muscle': ['muscle', 'body'],
            'skin': ['skin', 'dermatology'],
            'eye': ['eye', 'vision', 'sight'],
            'ear': ['ear', 'hearing'],
            'nose': ['nose', 'nasal'],
            'throat': ['throat', 'pharynx'],
            'mouth': ['mouth', 'oral'],
            'neck': ['neck', 'cervical'],
            'arm': ['arm', 'upper limb'],
            'leg': ['leg', 'lower limb'],
            'hand': ['hand', 'palm'],
            'foot': ['foot', 'feet'],
            'toe': ['toe', 'toes'],
            'finger': ['finger', 'fingers'],
            'knee': ['knee', 'patella'],
            'elbow': ['elbow', 'cubital'],
            'shoulder': ['shoulder', 'deltoid'],
            'hip': ['hip', 'pelvic'],
            'ankle': ['ankle', 'tarsal'],
            'wrist': ['wrist', 'carpal']
        }
        
        for term, synonyms in medical_terms.items():
            for synonym in synonyms:
                if synonym in user_words:
                    # Try to find related symptoms
                    for symptom in all_symptoms:
                        if symptom and term in symptom.lower():
                            matched_symptoms.append(symptom)
        
        return list(set(matched_symptoms))
    
    def calculate_disease_probability(self, matched_symptoms):
        """Calculate probability scores for diseases based on matched symptoms"""
        disease_scores = {}
        
        for disease, disease_symptoms in self.disease_symptoms_dict.items():
            if not disease_symptoms:
                continue
                
            # Calculate symptom overlap
            disease_symptoms_set = set(disease_symptoms)
            matched_symptoms_set = set(matched_symptoms)
            
            # Calculate Jaccard similarity
            intersection = len(disease_symptoms_set.intersection(matched_symptoms_set))
            union = len(disease_symptoms_set.union(matched_symptoms_set))
            
            if union > 0:
                jaccard_score = intersection / union
            else:
                jaccard_score = 0
            
            # Calculate symptom coverage
            coverage_score = intersection / len(disease_symptoms_set) if disease_symptoms_set else 0
            
            # Weighted score combining both metrics
            final_score = (jaccard_score * 0.6) + (coverage_score * 0.4)
            
            disease_scores[disease] = {
                'score': final_score,
                'matched_symptoms': intersection,
                'total_symptoms': len(disease_symptoms_set),
                'coverage': coverage_score
            }
        
        return disease_scores
    
    def predict_disease(self, user_text):
        """Main prediction function"""
        try:
            # Extract symptoms from user input
            matched_symptoms = self.extract_symptoms_from_text(user_text)
            
            if not matched_symptoms:
                return {
                    'success': False,
                    'message': 'No recognizable symptoms found in your input. Please describe your symptoms more clearly.',
                    'matched_symptoms': [],
                    'predictions': []
                }
            
            # Calculate disease probabilities
            disease_scores = self.calculate_disease_probability(matched_symptoms)
            
            # Sort diseases by score
            sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1]['score'], reverse=True)
            
            # Get top predictions with confidence scores
            predictions = []
            for disease, score_info in sorted_diseases[:5]:  # Top 5 predictions
                if score_info['score'] > 0:
                    confidence = min(score_info['score'] * 100, 95)  # Cap at 95%
                    
                    # Get precautions for this disease
                    precautions = self.disease_precautions_dict.get(disease, [])
                    
                    predictions.append({
                        'disease': disease,
                        'confidence': round(confidence, 1),
                        'matched_symptoms_count': score_info['matched_symptoms'],
                        'total_symptoms_count': score_info['total_symptoms'],
                        'coverage_percentage': round(score_info['coverage'] * 100, 1),
                        'precautions': precautions
                    })
            
            if not predictions:
                return {
                    'success': False,
                    'message': 'No matching diseases found. Please consult a healthcare professional.',
                    'matched_symptoms': matched_symptoms,
                    'predictions': []
                }
            
            return {
                'success': True,
                'message': f'Found {len(matched_symptoms)} matching symptoms. Here are the possible conditions:',
                'matched_symptoms': matched_symptoms,
                'predictions': predictions
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Error processing your request: {str(e)}',
                'matched_symptoms': [],
                'predictions': []
            }

# Initialize the diagnosis system
diagnosis_system = None

def initialize_system():
    """Initialize the diagnosis system"""
    global diagnosis_system
    print("Loading disease diagnosis system...")
    diagnosis_system = DiseaseDiagnosisSystem()
    diagnosis_system.load_data()
    print("System ready!")

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for disease prediction"""
    global diagnosis_system
    
    if not diagnosis_system:
        return jsonify({
            'success': False,
            'message': 'System not initialized',
            'matched_symptoms': [],
            'predictions': []
        })
    
    try:
        data = request.get_json()
        user_symptoms = data.get('symptoms', '').strip()
        
        if not user_symptoms:
            return jsonify({
                'success': False,
                'message': 'Please enter your symptoms.',
                'matched_symptoms': [],
                'predictions': []
            })
        
        # Get prediction from the diagnosis system
        result = diagnosis_system.predict_disease(user_symptoms)
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}',
            'matched_symptoms': [],
            'predictions': []
        })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    global diagnosis_system
    if diagnosis_system:
        return jsonify({
            'status': 'healthy',
            'diseases_loaded': len(diagnosis_system.disease_symptoms_dict),
            'precautions_loaded': len(diagnosis_system.disease_precautions_dict)
        })
    else:
        return jsonify({
            'status': 'not_initialized',
            'diseases_loaded': 0,
            'precautions_loaded': 0
        })

if __name__ == '__main__':
    # Initialize the system
    initialize_system()
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5003)
