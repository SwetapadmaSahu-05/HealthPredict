
# HealthPredict – ML-Based Early Disease Prediction and Preventive Healthcare Recommendation System

HealthPredict is a Machine Learning-based healthcare web application that predicts possible diseases based on user-selected clinical symptoms. It uses a trained Random Forest classifier to analyze symptoms and provides personalized preventive healthcare recommendations, including diet plans, medication guidance, workout suggestions, precautions, disease causes, and specialist recommendations.

The project demonstrates the integration of Machine Learning and web technologies to support early disease awareness and informed healthcare decisions.

## Key Features

- **Disease Prediction:** Predicts possible diseases based on selected clinical symptoms using a Random Forest classifier.
- **Prediction Confidence:** Displays the prediction confidence score for the identified condition.
- **Specialist Recommendation:** Suggests suitable medical specialists based on the predicted disease.
- **Medication Guidance:** Provides commonly prescribed medication information and precautions.
- **Diet Recommendations:** Displays disease-specific dietary suggestions.
- **Workout Plans:** Recommends suitable physical activities and exercises.
- **Disease Information:** Provides information about disease causes and associated risk levels.
- **Foods to Avoid:** Displays food items that should be avoided for specific conditions.
- **User Authentication:** Supports user registration, login, OTP verification, and password recovery.
- **User Dashboard:** Provides a personalized dashboard for accessing healthcare features.
- **Prediction History:** Allows users to view previous prediction records.
- **Health Reports:** Presents prediction results and related healthcare recommendations.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Database | Local database (healthproject.db) |
| ML Algorithm | Random Forest Classifier |
| Model Storage | Pickle (.pkl) |

## Machine Learning Model

HealthPredict uses the Random Forest Classification algorithm to predict possible diseases based on clinical symptoms.

**Model Configuration:**
- Algorithm: Random Forest Classifier
- Number of Estimators: 100
- Random State: 42
- Target Variable: `prognosis`
- Reported Accuracy: 97.62%

The model is trained using a clinical symptom dataset containing multiple disease categories and associated symptoms.

### Prediction Workflow

1. Users select their symptoms from the available symptom list.
2. The selected symptoms are preprocessed into the required input format.
3. The trained Random Forest model analyzes the input.
4. The system predicts the most probable disease.
5. The prediction result and confidence score are displayed.
6. Relevant healthcare recommendations are provided.

## Project Structure

```text
HealthPredict/
│
├── app.py
├── check_dataset.py
├── README.md
├── disease_model.pkl
├── symptom_columns.pkl
├── healthproject.db
│
├── dataset/
│   ├── Testing.csv
│   ├── Training.csv
│   ├── check_dataset.py
│   ├── diets.csv
│   ├── disease_causes.csv
│   ├── foods_to_avoid.csv
│   ├── medications.csv
│   ├── risk_levels.csv
│   ├── specialists.csv
│   └── workouts.csv
│
├── machine_learning/
│   ├── __pycache__/
│   ├── feature_columns.pkl
│   ├── get_symptoms.py
│   ├── label_encoder.pkl
│   ├── model_comparison.py
│   ├── predict.py
│   ├── preprocess_data.py
│   ├── random_forest_model.pkl
│   ├── test_prediction.py
│   └── train_model.py
│
├── static/
│   ├── css/
│   │   ├── admin_dashboard.css
│   │   ├── contact.css
│   │   ├── dashboard.css
│   │   ├── forgot_password.css
│   │   ├── history.css
│   │   ├── home.css
│   │   ├── login.css
│   │   ├── prediction.css
│   │   ├── profile.css
│   │   ├── register.css
│   │   ├── reset_password.css
│   │   ├── result.css
│   │   ├── style.css
│   │   └── verify_otp.css
│   │
│   ├── images/
│   │   ├── dashboard_doctor.png
│   │   ├── doctor.png
│   │   ├── exercise.png
│   │   ├── foods_to_avoid.png
│   │   ├── forgot_password.png
│   │   ├── healthy_food.png
│   │   ├── login_doctor.png
│   │   ├── logo.png
│   │   ├── medicine.png
│   │   ├── prediction_doctor.png
│   │   ├── register_doctor.png
│   │   ├── user1.jpg
│   │   ├── user2.jpg
│   │   ├── user3.jpg
│   │   └── verify_otp.png
│   │
│   ├── js/
│   │   ├── admin_dashboard.js
│   │   ├── contact.js
│   │   ├── dashboard.js
│   │   ├── forgot_password.js
│   │   ├── history.js
│   │   ├── home.js
│   │   ├── login.js
│   │   ├── prediction.js
│   │   ├── profile.js
│   │   ├── register.js
│   │   ├── reset_password.js
│   │   ├── result.js
│   │   └── verify_otp.js
│   │
│   └── videos/
│       └── health.mp4
│
└── templates/
    ├── admin_dashboard.html
    ├── contact.html
    ├── dashboard.html
    ├── forgot_password.html
    ├── healthproject.db
    ├── history.html
    ├── index.html
    ├── login.html
    ├── prediction.html
    ├── profile.html
    ├── register.html
    ├── reset_password.html
    ├── result.html
    └── verify_otp.html
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/HealthPredict.git
```

### 2. Navigate to the Project Directory

```bash
cd HealthPredict
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

Install the required Python libraries:

```bash
pip install flask pandas numpy scikit-learn
```

Install any additional dependencies required by the application.

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

Visit the following URL:

```text
http://127.0.0.1:5000/
```

Register an account or log in to explore the HealthPredict platform.

## Sample Prediction

**Input Symptoms:**
- Itching
- Skin Rash
- Nodal Skin Eruptions

**Sample Output:**
- Predicted Disease: Fungal Infection
- Prediction Confidence: 100%

*This is an illustrative example of model output, not a confirmed medical diagnosis.*

## Future Enhancements

- Integration of larger and more diverse clinical datasets.
- Improved model validation and performance evaluation.
- Integration of additional Machine Learning algorithms.
- Explainable AI for understanding prediction results.
- Integration with verified healthcare information sources.
- Improved accessibility and user experience.
- Additional healthcare recommendation features.

## Contributors

- Swetapadma Sahu

## Disclaimer

HealthPredict is an academic project developed for educational and informational purposes.

The predictions and recommendations provided by this application are intended for preliminary health awareness only. They do not replace professional medical diagnosis, advice, or treatment.

Users should always consult qualified healthcare professionals for medical concerns.

---

**Developed as a Machine Learning-Based Early Disease Prediction and Preventive Healthcare Recommendation System.**
