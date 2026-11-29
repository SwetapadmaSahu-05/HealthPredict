
# HealthPredict – ML-Based Early Disease Prediction and Preventive Healthcare Recommendation System

HealthPredict is a Machine Learning-based healthcare application that predicts possible diseases based on user-selected clinical symptoms. It provides preventive healthcare recommendations, including diet plans, medication guidance, workout suggestions, precautions, and specialist recommendations.

The project aims to demonstrate how Machine Learning can be integrated with healthcare applications to support early disease awareness and informed health decisions.

## Features

- **Disease Prediction:** Predicts possible diseases based on selected symptoms using a trained Random Forest classifier.
- **Prediction Confidence:** Displays the model's confidence score for the predicted disease.
- **Specialist Recommendation:** Suggests an appropriate medical specialist based on the predicted condition.
- **Medication Guidance:** Provides information about commonly prescribed medications and related precautions.
- **Diet Recommendations:** Displays disease-specific dietary suggestions.
- **Workout Recommendations:** Provides suitable physical activities and exercise suggestions.
- **Preventive Measures:** Displays precautions and preventive healthcare information.
- **Health Reports:** Generates downloadable reports containing prediction results and recommendations.
- **User Authentication:** Supports user registration and login.
- **User Profile:** Allows users to access and manage their profile information.
- **Healthcare Information:** Provides information about diseases and preventive healthcare.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Database | MySQL |
| Machine Learning Algorithm | Random Forest Classifier |

## Machine Learning Model

HealthPredict uses a Random Forest Classification algorithm to predict diseases from clinical symptoms.

**Model Configuration:**
- Algorithm: Random Forest Classifier
- Number of Estimators: 100
- Random State: 42
- Dataset Target Column: `prognosis`
- Reported Model Accuracy: 97.62%

The model is trained using a clinical symptom dataset containing multiple symptoms and disease categories.

### Prediction Workflow

1. The user selects symptoms from the available symptom list.
2. The selected symptoms are converted into the required input format.
3. The trained Machine Learning model processes the input.
4. The model predicts the most probable disease.
5. The application displays the predicted disease and confidence score.
6. Relevant healthcare recommendations are displayed.

## Project Structure

```text
HealthPredict/
│
├── app.py
├── requirements.txt
├── README.md
│
├── machine_learning/
│   ├── train_model.py
│   └── predict.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── prediction.html
│   ├── recommendation.html
│   ├── contact.html
│   └── profile.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── dataset/
│   └── Training.csv
│
└── models/
    └── trained_model.pkl
```

*Note: The directory structure is illustrative. Adjust it according to the actual files and folders in your repository.*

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

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Database

- Install and start MySQL.
- Create the required database.
- Configure the database credentials in the application.
- Execute the required database schema or initialization script.

### 6. Train the Machine Learning Model

```bash
python machine_learning/train_model.py
```

Make sure the required training dataset is available in the configured dataset directory.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Sample Prediction

**Input Symptoms:**
- Itching
- Skin Rash
- Nodal Skin Eruptions

**Sample Output:**
- Predicted Disease: Fungal Infection
- Prediction Confidence: 100%

*The output is an illustrative example and does not represent a medical diagnosis.*

## Applications

- Early disease awareness through symptom-based prediction.
- Preventive healthcare education.
- Personalized healthcare information.
- Understanding the application of Machine Learning in healthcare.
- Academic research and demonstration of intelligent healthcare systems.

## Future Enhancements

- Integration of more diverse and clinically validated datasets.
- Improved model evaluation and validation.
- Integration of additional Machine Learning algorithms.
- Enhanced prediction explainability.
- Integration with verified healthcare information sources.
- Improved user experience and accessibility.
- Integration with healthcare professionals for better guidance.


## Disclaimer

HealthPredict is an academic project developed for educational and informational purposes. Its predictions and recommendations are intended for preliminary health awareness only.

The application does not provide medical diagnoses or replace professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

---

**Developed as a Machine Learning-Based Early Disease Prediction and Preventive Healthcare Recommendation System.**
