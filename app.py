
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    send_file
)

import sqlite3
import os
import json
import io
import re

import pandas as pd
import joblib

from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


# =========================================================
# FLASK APPLICATION
# =========================================================

app = Flask(__name__)

app.secret_key = "healthpredict_secret_key_2026"


# =========================================================
# PATHS
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE = os.path.join(
    BASE_DIR,
    "healthproject.db"
)

TRAINING_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "Training.csv"
)

DIETS_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "diets.csv"
)

FOODS_TO_AVOID_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "foods_to_avoid.csv"
)

DISEASE_CAUSES_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "disease_causes.csv"
)

MEDICATIONS_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "medications.csv"
)

RISK_LEVELS_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "risk_levels.csv"
)

SPECIALISTS_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "specialists.csv"
)

WORKOUTS_FILE = os.path.join(
    BASE_DIR,
    "dataset",
    "workouts.csv"
)


# =========================================================
# MODEL PATHS
# =========================================================

MODEL_PATHS = [
    os.path.join(
        BASE_DIR,
        "disease_model.pkl"
    ),
    os.path.join(
        BASE_DIR,
        "machine_learning",
        "disease_model.pkl"
    )
]

SYMPTOM_PATHS = [
    os.path.join(
        BASE_DIR,
        "symptom_columns.pkl"
    ),
    os.path.join(
        BASE_DIR,
        "machine_learning",
        "symptom_columns.pkl"
    )
]


# =========================================================
# LOAD MACHINE LEARNING MODEL
# =========================================================

model = None

for path in MODEL_PATHS:

    if os.path.exists(path):

        try:

            model = joblib.load(path)

            print(
                "Disease model loaded from:",
                path
            )

            break

        except Exception as e:

            print(
                "Error loading model:",
                e
            )


if model is None:

    print(
        "WARNING: disease_model.pkl was not found."
    )


# =========================================================
# LOAD SYMPTOM COLUMNS
# =========================================================

symptom_columns = []

for path in SYMPTOM_PATHS:

    if os.path.exists(path):

        try:

            symptom_columns = joblib.load(path)

            if hasattr(
                symptom_columns,
                "tolist"
            ):

                symptom_columns = (
                    symptom_columns.tolist()
                )

            symptom_columns = list(
                symptom_columns
            )

            print(
                "Symptom columns loaded from:",
                path
            )

            break

        except Exception as e:

            print(
                "Error loading symptom columns:",
                e
            )


# =========================================================
# FALLBACK: GET SYMPTOMS FROM Training.csv
# =========================================================

if not symptom_columns:

    if os.path.exists(TRAINING_FILE):

        try:

            training_data = pd.read_csv(
                TRAINING_FILE
            )

            if "prognosis" in training_data.columns:

                symptom_columns = [
                    column
                    for column in training_data.columns
                    if column != "prognosis"
                ]

            elif "Disease" in training_data.columns:

                symptom_columns = [
                    column
                    for column in training_data.columns
                    if column != "Disease"
                ]

            elif "disease" in training_data.columns:

                symptom_columns = [
                    column
                    for column in training_data.columns
                    if column != "disease"
                ]

            else:

                symptom_columns = list(
                    training_data.columns[:-1]
                )

            print(
                "Symptom columns loaded from Training.csv"
            )

        except Exception as e:

            print(
                "Error reading Training.csv:",
                e
            )


# =========================================================
# LOAD TRAINING DATA
# =========================================================

if os.path.exists(TRAINING_FILE):

    try:

        training_data = pd.read_csv(
            TRAINING_FILE
        )

        print(
            "Training dataset loaded successfully."
        )

    except Exception as e:

        training_data = pd.DataFrame()

        print(
            "Error loading Training.csv:",
            e
        )

else:

    training_data = pd.DataFrame()

    print(
        "WARNING: Training.csv not found."
    )


# =========================================================
# GENERIC CSV LOADER
# =========================================================

def load_csv_file(file_path, display_name):

    if not os.path.exists(file_path):

        print(
            "WARNING:",
            display_name,
            "not found."
        )

        return pd.DataFrame()

    try:

        dataframe = pd.read_csv(
            file_path
        )

        print(
            display_name,
            "loaded successfully."
        )

        print(
            display_name,
            "columns:",
            list(dataframe.columns)
        )

        return dataframe

    except Exception as e:

        print(
            "Error loading",
            display_name,
            ":",
            e
        )

        return pd.DataFrame()


# =========================================================
# LOAD ALL RECOMMENDATION DATA
# =========================================================

diet_data = load_csv_file(
    DIETS_FILE,
    "diets.csv"
)

foods_to_avoid_data = load_csv_file(
    FOODS_TO_AVOID_FILE,
    "foods_to_avoid.csv"
)

disease_causes_data = load_csv_file(
    DISEASE_CAUSES_FILE,
    "disease_causes.csv"
)

medications_data = load_csv_file(
    MEDICATIONS_FILE,
    "medications.csv"
)

risk_levels_data = load_csv_file(
    RISK_LEVELS_FILE,
    "risk_levels.csv"
)

specialists_data = load_csv_file(
    SPECIALISTS_FILE,
    "specialists.csv"
)

workouts_data = load_csv_file(
    WORKOUTS_FILE,
    "workouts.csv"
)


# =========================================================
# DISEASE NAME NORMALIZATION
# =========================================================

def normalize_disease_name(value):

    value = str(value).strip().lower()

    value = re.sub(
        r"[^a-z0-9]+",
        "",
        value
    )

    aliases = {
        "pepticulcerdiseae": "pepticulcerdisease",
        "hepatitisa": "hepatitisa",
        "dimorphichemmorhoidspiles": "dimorphichemorrhoidspiles",
        "osteoarthristis": "osteoarthritis",
        "vertigorparoymsalpositionalvertigo":
            "vertigoparoxysmalpositionalvertigo",
        "vertigoparoymsalpositionalvertigo":
            "vertigoparoxysmalpositionalvertigo"
    }

    return aliases.get(
        value,
        value
    )


# =========================================================
# FIND DISEASE ROW
# =========================================================

def find_disease_row(
    dataframe,
    predicted_disease
):

    if dataframe.empty:

        return None

    disease_column = None

    for column in dataframe.columns:

        column_name = (
            str(column)
            .strip()
            .lower()
        )

        if column_name in [
            "disease",
            "prognosis",
            "diagnosis"
        ]:

            disease_column = column

            break

    if disease_column is None:

        return None

    normalized_prediction = (
        normalize_disease_name(
            predicted_disease
        )
    )

    normalized_diseases = (
        dataframe[disease_column]
        .astype(str)
        .apply(normalize_disease_name)
    )

    matching_rows = dataframe[
        normalized_diseases
        == normalized_prediction
    ]

    if matching_rows.empty:

        return None

    return matching_rows.iloc[0]


# =========================================================
# FIND SPECIALIST
# =========================================================

def find_specialist_row(
    predicted_disease
):

    return find_disease_row(
        specialists_data,
        predicted_disease
    )


# =========================================================
# FIND WORKOUT
# =========================================================

def find_workout_row(
    predicted_disease
):

    return find_disease_row(
        workouts_data,
        predicted_disease
    )


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_db_connection():

    connection = sqlite3.connect(
        DATABASE
    )

    connection.row_factory = sqlite3.Row

    return connection


# =========================================================
# INITIALIZE DATABASE
# =========================================================

def init_db():

    connection = get_db_connection()

    # -----------------------------------------------------
    # USERS
    # -----------------------------------------------------

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # -----------------------------------------------------
    # ADMINS
    # -----------------------------------------------------

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS admins
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        """
    )

    # -----------------------------------------------------
    # CONTACT MESSAGES
    # -----------------------------------------------------

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS contact_messages
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # -----------------------------------------------------
    # PREDICTIONS
    # -----------------------------------------------------

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS predictions
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            disease TEXT NOT NULL,
            confidence REAL,
            symptoms TEXT,
            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id)
            REFERENCES users(id)
        )
        """
    )

    # -----------------------------------------------------
    # DEFAULT ADMIN
    # -----------------------------------------------------

    admin_email = "admin@healthpredict.com"
    admin_password = "Admin@123"

    existing_admin = connection.execute(
        """
        SELECT id
        FROM admins
        WHERE email = ?
        """,
        (admin_email,)
    ).fetchone()

    if existing_admin is None:

        hashed_password = generate_password_hash(
            admin_password
        )

        connection.execute(
            """
            INSERT INTO admins
            (
                email,
                password
            )
            VALUES (?, ?)
            """,
            (
                admin_email,
                hashed_password
            )
        )

    connection.commit()

    connection.close()

    print(
        "Database initialized successfully."
    )


# =========================================================
# HOME
# =========================================================

@app.route("/")
def index():

    return render_template(
        "index.html"
    )


# =========================================================
# ABOUT
# =========================================================

@app.route("/about")
def about():

    return render_template(
        "about.html"
    )


# =========================================================
# REGISTER
# =========================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        if not name or not email or not password:

            flash(
                "Please fill in all fields.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        connection = get_db_connection()

        existing_user = connection.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        if existing_user:

            connection.close()

            flash(
                "An account with this email already exists.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        hashed_password = generate_password_hash(
            password
        )

        connection.execute(
            """
            INSERT INTO users
            (
                name,
                email,
                password
            )
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                hashed_password
            )
        )

        connection.commit()

        connection.close()

        flash(
            "Registration successful. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "register.html"
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        if not email or not password:

            flash(
                "Please enter email and password.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        connection = get_db_connection()

        # -------------------------------------------------
        # ADMIN
        # -------------------------------------------------

        admin = connection.execute(
            """
            SELECT *
            FROM admins
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        if admin:

            if check_password_hash(
                admin["password"],
                password
            ):

                session.clear()

                session["admin_id"] = admin["id"]
                session["admin_email"] = admin["email"]

                connection.close()

                return redirect(
                    url_for("admin_dashboard")
                )

            connection.close()

            flash(
                "Invalid email or password.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        # -------------------------------------------------
        # NORMAL USER
        # -------------------------------------------------

        user = connection.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        connection.close()

        if user:

            if check_password_hash(
                user["password"],
                password
            ):

                session.clear()

                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                session["user_email"] = user["email"]

                return redirect(
                    url_for("dashboard")
                )

        flash(
            "Invalid email or password.",
            "error"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "login.html"
    )


# =========================================================
# USER DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        if "admin_id" in session:

            return redirect(
                url_for("admin_dashboard")
            )

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    total_predictions = connection.execute(
        """
        SELECT COUNT(*) AS count
        FROM predictions
        WHERE user_id = ?
        """,
        (session["user_id"],)
    ).fetchone()["count"]

    recent_prediction = connection.execute(
        """
        SELECT *
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (session["user_id"],)
    ).fetchone()

    connection.close()

    reports = total_predictions

    return render_template(
        "dashboard.html",
        user_name=session.get(
            "user_name",
            "User"
        ),
        total_predictions=total_predictions,
        reports=reports,
        recent_prediction=recent_prediction,
        specialist=None
    )


# =========================================================
# PROFILE
# =========================================================


# =========================================================
# PROFILE PAGE
# =========================================================

@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()

    user = connection.execute(
        """
        SELECT
            id,
            name,
            email,
            created_at
        FROM users
        WHERE id = ?
        """,
        (session["user_id"],)
    ).fetchone()

    connection.close()

    if not user:
        session.clear()
        flash("User account not found. Please login again.", "error")
        return redirect(url_for("login"))

    return render_template(
        "profile.html",
        user=user
    )


# =========================================================
# PREDICTION PAGE
# =========================================================

@app.route("/prediction")
def prediction():

    if "admin_id" in session:

        return redirect(
            url_for("admin_dashboard")
        )

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    return render_template(
        "prediction.html",
        symptom_columns=symptom_columns
    )


# =========================================================
# PREDICT
# =========================================================

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    selected_symptoms = request.form.getlist(
        "symptoms"
    )

    print(
        "Selected symptoms:",
        selected_symptoms
    )

    if not selected_symptoms:

        flash(
            "Please select at least one symptom.",
            "error"
        )

        return redirect(
            url_for("prediction")
        )

    if model is None:

        flash(
            "Prediction model is not available.",
            "error"
        )

        return redirect(
            url_for("prediction")
        )

    connection = None

    try:

        # =================================================
        # CREATE MODEL INPUT
        # =================================================

        input_data = {}

        for symptom in symptom_columns:

            input_data[symptom] = (
                1
                if symptom in selected_symptoms
                else 0
            )

        input_df = pd.DataFrame(
            [input_data]
        )

        # =================================================
        # PREDICTION
        # =================================================

        prediction_result = model.predict(
            input_df
        )

        predicted_disease = str(
            prediction_result[0]
        )

        print(
            "Predicted disease:",
            predicted_disease
        )

        # =================================================
        # CONFIDENCE
        # =================================================

        confidence = 0

        try:

            probabilities = model.predict_proba(
                input_df
            )

            confidence = round(
                float(
                    max(probabilities[0])
                ) * 100,
                2
            )

        except Exception as e:

            print(
                "Confidence error:",
                e
            )

            confidence = 0

        # =================================================
        # DEFAULT INFORMATION
        # =================================================

        description = (
            "The machine learning model generated "
            "this result from the selected symptom pattern."
        )

        causes = (
            "Possible causes vary between individuals "
            "and require professional medical evaluation."
        )

        # -------------------------------------------------
        # SPECIALIST DEFAULTS
        # -------------------------------------------------

        specialist = "General Physician"

        specialist_department = "General Medicine"

        consultation_priority = (
            "Routine consultation"
        )

        # -------------------------------------------------
        # DIET DEFAULTS
        # -------------------------------------------------

        diet = "Balanced Diet"

        recommended_foods = (
            "Yogurt, leafy vegetables, citrus fruits"
        )

        water_intake = "2–3 L/day"

        meal_frequency = "3 balanced meals"

        diet_notes = (
            "Maintain a balanced diet and follow "
            "professional dietary advice."
        )

        # -------------------------------------------------
        # FOOD DEFAULTS
        # -------------------------------------------------

        foods_to_avoid = (
            "Avoid foods that you know cause intolerance "
            "or worsen your symptoms."
        )

        food_avoid_reason = (
            "Dietary triggers may vary between individuals."
        )

        alternative_foods = (
            "Choose fresh, balanced and nutritious foods."
        )

        # -------------------------------------------------
        # MEDICATION DEFAULTS
        # -------------------------------------------------

        medication = (
            "Do not start, stop, or change medication "
            "based only on this prediction. Consult a "
            "qualified healthcare professional."
        )

        common_medication = (
            "No medication information is available "
            "for this condition in the dataset."
        )

        medication_type = "Reference information"

        typical_use = (
            "Refer to a qualified healthcare professional "
            "for appropriate treatment."
        )

        medication_note = (
            "Do not start, stop, or change medication "
            "based only on this prediction."
        )

        # -------------------------------------------------
        # WORKOUT DEFAULTS
        # -------------------------------------------------

        exercise = (
            "Choose physical activity appropriate for "
            "your health condition and follow "
            "professional advice."
        )

        workout_duration = "20–30 minutes"

        workout_frequency = "3–5 days per week"

        workout_benefits = (
            "Supports general physical fitness "
            "and overall wellbeing."
        )

        # -------------------------------------------------
        # OTHER DEFAULTS
        # -------------------------------------------------

        precautions = (
            "Monitor your symptoms and consult a "
            "healthcare professional for proper evaluation."
        )

        primary_cause = (
            "Possible causes vary between individuals "
            "and require professional medical evaluation."
        )

        risk_factors = (
            "Risk factors may vary between individuals."
        )

        prevention = (
            "Follow healthy lifestyle practices and "
            "professional preventive advice."
        )

        risk_level = "Not specified"

        urgency = "Consult a healthcare professional"

        hospital_visit = "Consult a healthcare professional"

        # =================================================
        # SPECIALIST INFORMATION
        # =================================================

        try:

            specialist_row = find_specialist_row(
                predicted_disease
            )

            if specialist_row is not None:

                for column in specialist_row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        specialist_row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "specialist",
                        "recommended specialist",
                        "recommended_specialist"
                    ]:

                        specialist = value

                    elif column_name in [
                        "department",
                        "specialist department",
                        "specialist_department"
                    ]:

                        specialist_department = value

                    elif column_name in [
                        "consultation priority",
                        "consultation_priority",
                        "priority"
                    ]:

                        consultation_priority = value

            else:

                print(
                    "No specialist information found for:",
                    predicted_disease
                )

        except Exception as e:

            print(
                "Specialist information error:",
                e
            )

        # =================================================
        # WORKOUT INFORMATION
        # =================================================

        try:

            workout_row = find_workout_row(
                predicted_disease
            )

            if workout_row is not None:

                for column in workout_row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        workout_row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "exercise",
                        "recommended exercise",
                        "recommended_exercise",
                        "workout",
                        "recommended workout",
                        "recommended_workout"
                    ]:

                        exercise = value

                    elif column_name in [
                        "duration",
                        "exercise duration",
                        "workout duration"
                    ]:

                        workout_duration = value

                    elif column_name in [
                        "frequency",
                        "exercise frequency",
                        "workout frequency"
                    ]:

                        workout_frequency = value

                    elif column_name in [
                        "benefits",
                        "benefit",
                        "workout benefits",
                        "exercise benefits"
                    ]:

                        workout_benefits = value

            else:

                print(
                    "No workout information found for:",
                    predicted_disease
                )

        except Exception as e:

            print(
                "Workout information error:",
                e
            )

        # =================================================
        # DIET INFORMATION
        # =================================================

        try:

            row = find_disease_row(
                diet_data,
                predicted_disease
            )

            if row is not None:

                for column in row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "diet",
                        "diet plan",
                        "diet_plan"
                    ]:

                        diet = value

                    elif column_name in [
                        "recommended_foods",
                        "recommended foods",
                        "foods"
                    ]:

                        recommended_foods = value

                    elif column_name in [
                        "water_intake",
                        "water intake"
                    ]:

                        water_intake = value

                    elif column_name in [
                        "meal_frequency",
                        "meal frequency"
                    ]:

                        meal_frequency = value

                    elif column_name in [
                        "diet_notes",
                        "diet notes",
                        "notes"
                    ]:

                        diet_notes = value

                    elif column_name in [
                        "foods_to_avoid",
                        "foods to avoid",
                        "avoid"
                    ]:

                        foods_to_avoid = value

        except Exception as e:

            print(
                "Diet information error:",
                e
            )

        # =================================================
        # FOOD INFORMATION
        # =================================================

        try:

            row = find_disease_row(
                foods_to_avoid_data,
                predicted_disease
            )

            if row is not None:

                for column in row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "foods to avoid",
                        "foods_to_avoid",
                        "avoid",
                        "foods avoid"
                    ]:

                        foods_to_avoid = value

                    elif column_name in [
                        "reason",
                        "avoid reason"
                    ]:

                        food_avoid_reason = value

                    elif column_name in [
                        "alternative foods",
                        "alternative_foods",
                        "alternatives",
                        "alternative"
                    ]:

                        alternative_foods = value

        except Exception as e:

            print(
                "Foods-to-avoid information error:",
                e
            )

        # =================================================
        # DISEASE CAUSES
        # =================================================

        try:

            row = find_disease_row(
                disease_causes_data,
                predicted_disease
            )

            if row is not None:

                for column in row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "primary cause",
                        "primary_cause",
                        "cause"
                    ]:

                        primary_cause = value

                    elif column_name in [
                        "risk factors",
                        "risk_factors",
                        "risk factor"
                    ]:

                        risk_factors = value

                    elif column_name in [
                        "prevention",
                        "preventive measures",
                        "preventive_measures"
                    ]:

                        prevention = value

        except Exception as e:

            print(
                "Disease causes information error:",
                e
            )

        # =================================================
        # MEDICATION INFORMATION
        # =================================================

        try:

            row = find_disease_row(
                medications_data,
                predicted_disease
            )

            if row is not None:

                for column in row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "common medication",
                        "common_medication",
                        "medication"
                    ]:

                        common_medication = value

                    elif column_name in [
                        "medication type",
                        "medication_type"
                    ]:

                        medication_type = value

                    elif column_name in [
                        "typical use",
                        "typical_use",
                        "use"
                    ]:

                        typical_use = value

                    elif column_name in [
                        "important note",
                        "important_note",
                        "note"
                    ]:

                        medication_note = value

        except Exception as e:

            print(
                "Medication information error:",
                e
            )

        # =================================================
        # RISK LEVEL
        # =================================================

        try:

            row = find_disease_row(
                risk_levels_data,
                predicted_disease
            )

            if row is not None:

                for column in row.index:

                    column_name = (
                        str(column)
                        .strip()
                        .lower()
                    )

                    value = str(
                        row[column]
                    ).strip()

                    if value.lower() == "nan":

                        continue

                    if column_name in [
                        "risk level",
                        "risk_level"
                    ]:

                        risk_level = value

                    elif column_name == "urgency":

                        urgency = value

                    elif column_name in [
                        "hospital visit",
                        "hospital_visit"
                    ]:

                        hospital_visit = value

        except Exception as e:

            print(
                "Risk-level information error:",
                e
            )

        # =================================================
        # SAVE PREDICTION
        # =================================================

        connection = get_db_connection()

        connection.execute(
            """
            INSERT INTO predictions
            (
                user_id,
                disease,
                confidence,
                symptoms,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                session["user_id"],
                predicted_disease,
                confidence,
                json.dumps(
                    selected_symptoms
                ),
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            )
        )

        connection.commit()

        connection.close()

        connection = None

        # =================================================
        # RESULT PAGE
        # =================================================

        return render_template(
            "result.html",

            disease_name=predicted_disease,

            confidence=confidence,

            selected_symptoms=selected_symptoms,

            description=description,

            causes=causes,

            specialist=specialist,

            specialist_department=specialist_department,

            consultation_priority=consultation_priority,

            diet=diet,

            recommended_foods=recommended_foods,

            water_intake=water_intake,

            meal_frequency=meal_frequency,

            diet_notes=diet_notes,

            foods_to_avoid=foods_to_avoid,

            food_avoid_reason=food_avoid_reason,

            alternative_foods=alternative_foods,

            medication=medication,

            exercise=exercise,

            workout_duration=workout_duration,

            workout_frequency=workout_frequency,

            workout_benefits=workout_benefits,

            precautions=precautions,

            primary_cause=primary_cause,

            risk_factors=risk_factors,

            prevention=prevention,

            common_medication=common_medication,

            medication_type=medication_type,

            typical_use=typical_use,

            medication_note=medication_note,

            risk_level=risk_level,

            urgency=urgency,

            hospital_visit=hospital_visit
        )

    except sqlite3.Error as e:

        print(
            "Database error:",
            e
        )

        if connection is not None:

            try:

                connection.rollback()
                connection.close()

            except Exception:

                pass

        flash(
            "Could not save prediction.",
            "error"
        )

        return redirect(
            url_for("prediction")
        )

    except Exception as e:

        print(
            "Prediction error:",
            e
        )

        if connection is not None:

            try:

                connection.close()

            except Exception:

                pass

        flash(
            "An error occurred while generating the prediction.",
            "error"
        )

        return redirect(
            url_for("prediction")
        )


# =========================================================
# HISTORY
# =========================================================

@app.route("/history")
def history():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    predictions = connection.execute(
        """
        SELECT *
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (session["user_id"],)
    ).fetchall()

    connection.close()

    history_data = []

    for prediction_item in predictions:

        item = dict(
            prediction_item
        )

        # -------------------------------------------------
        # CONVERT SYMPTOMS JSON INTO LIST
        # -------------------------------------------------

        try:

            item["symptoms"] = json.loads(
                item.get(
                    "symptoms",
                    "[]"
                )
            )

        except Exception:

            item["symptoms"] = []

        # -------------------------------------------------
        # DEFAULT RISK LEVEL
        # -------------------------------------------------

        item["risk_level"] = "Not Available"

        # -------------------------------------------------
        # FIND RISK LEVEL FROM CSV
        # -------------------------------------------------

        risk_row = find_disease_row(
            risk_levels_data,
            item.get(
                "disease",
                ""
            )
        )

        # IMPORTANT:
        # find_disease_row() returns a Pandas Series.
        # Do NOT use "if risk_row:" because that causes:
        # ValueError: The truth value of a Series is ambiguous.

        if risk_row is not None:

            try:

                # Risk Level
                if "Risk Level" in risk_row.index:

                    value = risk_row["Risk Level"]

                    if pd.notna(value):

                        item["risk_level"] = str(
                            value
                        ).strip()

                # risk_level
                elif "risk_level" in risk_row.index:

                    value = risk_row["risk_level"]

                    if pd.notna(value):

                        item["risk_level"] = str(
                            value
                        ).strip()

                # Risk
                elif "Risk" in risk_row.index:

                    value = risk_row["Risk"]

                    if pd.notna(value):

                        item["risk_level"] = str(
                            value
                        ).strip()

            except Exception as e:

                print(
                    "History risk-level error:",
                    e
                )

                item["risk_level"] = "Not Available"

        history_data.append(
            item
        )

    return render_template(
        "history.html",
        predictions=history_data
    )


# =========================================================
# RECOMMENDATION
# =========================================================

@app.route("/recommendation")
def recommendation():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    return redirect(
        url_for("prediction")
    )


# =========================================================
# CONTACT
# =========================================================

@app.route(
    "/contact",
    methods=["GET", "POST"]
)
def contact():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip()

        message = request.form.get(
            "message",
            ""
        ).strip()

        if not name or not email or not message:

            flash(
                "Please fill in all fields.",
                "error"
            )

            return redirect(
                url_for("contact")
            )

        connection = get_db_connection()

        connection.execute(
            """
            INSERT INTO contact_messages
            (
                name,
                email,
                message
            )
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                message
            )
        )

        connection.commit()

        connection.close()

        flash(
            "Thank you! Your message has been submitted.",
            "success"
        )

        return redirect(
            url_for("contact")
        )

    return render_template(
        "contact.html"
    )


# =========================================================
# ADMIN DASHBOARD
# =========================================================

@app.route("/admin-dashboard")
def admin_dashboard():

    if "admin_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    total_users = connection.execute(
        """
        SELECT COUNT(*) AS count
        FROM users
        """
    ).fetchone()["count"]

    total_predictions = connection.execute(
        """
        SELECT COUNT(*) AS count
        FROM predictions
        """
    ).fetchone()["count"]

    total_messages = connection.execute(
        """
        SELECT COUNT(*) AS count
        FROM contact_messages
        """
    ).fetchone()["count"]

    users = connection.execute(
        """
        SELECT
            id,
            name,
            email,
            created_at
        FROM users
        ORDER BY id DESC
        """
    ).fetchall()

    messages = connection.execute(
        """
        SELECT *
        FROM contact_messages
        ORDER BY id DESC
        """
    ).fetchall()

    connection.close()

    return render_template(
        "admin_dashboard.html",
        
        total_users=total_users,

        total_predictions=total_predictions,

        total_messages=total_messages,

        users=users,

        messages=messages
    )


# =========================================================
# ADMIN LOGOUT
# =========================================================

@app.route("/admin-logout")
def admin_logout():

    session.clear()

    return redirect(
        url_for("login")
    )


# =========================================================
# FORGOT PASSWORD
# =========================================================

@app.route(
    "/forgot-password",
    methods=["GET", "POST"]
)
def forgot_password():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        connection = get_db_connection()

        user = connection.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        connection.close()

        if not user:

            flash(
                "No account was found with this email.",
                "error"
            )

            return redirect(
                url_for("forgot_password")
            )

        session["reset_email"] = email

        session["reset_otp"] = "123456"

        flash(
            "OTP generated. For this project demo, use OTP 123456.",
            "success"
        )

        return redirect(
            url_for("verify_otp")
        )

    return render_template(
        "forgot_password.html"
    )


# =========================================================
# VERIFY OTP
# =========================================================

@app.route(
    "/verify-otp",
    methods=["GET", "POST"]
)
def verify_otp():

    if "reset_email" not in session:

        return redirect(
            url_for("forgot_password")
        )

    if request.method == "POST":

        otp = request.form.get(
            "otp",
            ""
        ).strip()

        if otp == session.get(
            "reset_otp"
        ):

            session["otp_verified"] = True

            return redirect(
                url_for("reset_password")
            )

        flash(
            "Invalid OTP.",
            "error"
        )

        return redirect(
            url_for("verify_otp")
        )

    return render_template(
        "verify_otp.html"
    )


# =========================================================
# RESET PASSWORD
# =========================================================

@app.route(
    "/reset-password",
    methods=["GET", "POST"]
)
def reset_password():

    if not session.get(
        "otp_verified"
    ):

        return redirect(
            url_for("forgot_password")
        )

    if request.method == "POST":

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not password or not confirm_password:

            flash(
                "Please fill in all fields.",
                "error"
            )

            return redirect(
                url_for("reset_password")
            )

        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "error"
            )

            return redirect(
                url_for("reset_password")
            )

        email = session.get(
            "reset_email"
        )

        hashed_password = generate_password_hash(
            password
        )

        connection = get_db_connection()

        connection.execute(
            """
            UPDATE users
            SET password = ?
            WHERE email = ?
            """,
            (
                hashed_password,
                email
            )
        )

        connection.commit()

        connection.close()

        session.pop(
            "reset_email",
            None
        )

        session.pop(
            "reset_otp",
            None
        )

        session.pop(
            "otp_verified",
            None
        )

        flash(
            "Password reset successfully. Please login.",
            "success"
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "reset_password.html"
    )


# =========================================================
# DOWNLOAD REPORT
# =========================================================

@app.route("/download-report")
def download_report():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    prediction_item = connection.execute(
        """
        SELECT *
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (session["user_id"],)
    ).fetchone()

    connection.close()

    if not prediction_item:

        flash(
            "No prediction report is available.",
            "error"
        )

        return redirect(
            url_for("prediction")
        )

    try:

        selected_symptoms = json.loads(
            prediction_item["symptoms"]
        )

    except Exception:

        selected_symptoms = []

    report = []

    report.append(
        "HEALTHPREDICT"
    )

    report.append(
        "AI-Powered Disease Prediction & Preventive Healthcare Recommendation System"
    )

    report.append("")

    report.append(
        "----------------------------------------"
    )

    report.append(
        "PREDICTION REPORT"
    )

    report.append(
        "----------------------------------------"
    )

    report.append("")

    report.append(
        "Predicted Condition: "
        + str(
            prediction_item["disease"]
        )
    )

    report.append(
        "Prediction Confidence: "
        + str(
            prediction_item["confidence"]
        )
        + "%"
    )

    report.append(
        "Date: "
        + str(
            prediction_item["created_at"]
        )
    )

    report.append("")

    report.append(
        "Selected Symptoms:"
    )

    if selected_symptoms:

        for symptom in selected_symptoms:

            report.append(
                "- "
                + symptom.replace(
                    "_",
                    " "
                ).title()
            )

    else:

        report.append(
            "- No symptoms recorded"
        )

    report.append("")

    report_disease = prediction_item["disease"]

    # =====================================================
    # CAUSES
    # =====================================================

    causes_row = find_disease_row(
        disease_causes_data,
        report_disease
    )

    report.append(
        "Causes & Prevention:"
    )

    if causes_row is not None:

        for column in causes_row.index:

            column_name = (
                str(column)
                .strip()
                .lower()
            )

            if column_name not in [
                "disease",
                "prognosis",
                "diagnosis"
            ]:

                value = str(
                    causes_row[column]
                ).strip()

                if value.lower() != "nan":

                    report.append(
                        str(column)
                        + ": "
                        + value
                    )

    else:

        report.append(
            "No causes/prevention information available."
        )

    report.append("")

    # =====================================================
    # SPECIALIST
    # =====================================================

    specialist_row = find_specialist_row(
        report_disease
    )

    report.append(
        "Recommended Specialist:"
    )

    if specialist_row is not None:

        for column in specialist_row.index:

            column_name = (
                str(column)
                .strip()
                .lower()
            )

            if column_name not in [
                "disease",
                "prognosis",
                "diagnosis"
            ]:

                value = str(
                    specialist_row[column]
                ).strip()

                if value.lower() != "nan":

                    report.append(
                        str(column)
                        + ": "
                        + value
                    )

    else:

        report.append(
            "General Physician"
        )

    report.append("")

    # =====================================================
    # WORKOUT
    # =====================================================

    workout_row = find_workout_row(
        report_disease
    )

    report.append(
        "Exercise & Workout:"
    )

    if workout_row is not None:

        for column in workout_row.index:

            column_name = (
                str(column)
                .strip()
                .lower()
            )

            if column_name not in [
                "disease",
                "prognosis",
                "diagnosis"
            ]:

                value = str(
                    workout_row[column]
                ).strip()

                if value.lower() != "nan":

                    report.append(
                        str(column)
                        + ": "
                        + value
                    )

    else:

        report.append(
            "No workout information available."
        )

    report.append("")

    # =====================================================
    # MEDICATION
    # =====================================================

    medication_row = find_disease_row(
        medications_data,
        report_disease
    )

    report.append(
        "Medication Reference:"
    )

    if medication_row is not None:

        for column in medication_row.index:

            column_name = (
                str(column)
                .strip()
                .lower()
            )

            if column_name not in [
                "disease",
                "prognosis",
                "diagnosis"
            ]:

                value = str(
                    medication_row[column]
                ).strip()

                if value.lower() != "nan":

                    report.append(
                        str(column)
                        + ": "
                        + value
                    )

    else:

        report.append(
            "No medication information available."
        )

    report.append("")

    # =====================================================
    # RISK
    # =====================================================

    risk_row = find_disease_row(
        risk_levels_data,
        report_disease
    )

    report.append(
        "Risk & Urgency:"
    )

    if risk_row is not None:

        for column in risk_row.index:

            column_name = (
                str(column)
                .strip()
                .lower()
            )

            if column_name not in [
                "disease",
                "prognosis",
                "diagnosis"
            ]:

                value = str(
                    risk_row[column]
                ).strip()

                if value.lower() != "nan":

                    report.append(
                        str(column)
                        + ": "
                        + value
                    )

    else:

        report.append(
            "No risk-level information available."
        )

    report.append("")

    # =====================================================
    # IMPORTANT NOTICE
    # =====================================================

    report.append(
        "Important Health Notice:"
    )

    report.append(
        "This prediction is intended for preliminary "
        "health awareness only and should not be "
        "considered a medical diagnosis."
    )

    report.append(
        "Please consult a qualified healthcare "
        "professional for proper evaluation and treatment."
    )

    report_text = "\n".join(
        report
    )

    file_data = io.BytesIO(
        report_text.encode(
            "utf-8"
        )
    )

    file_data.seek(0)

    return send_file(
        file_data,
        as_attachment=True,
        download_name="HealthPredict_Report.txt",
        mimetype="text/plain"
    )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("login")
    )


# =========================================================
# ERROR HANDLERS
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    return (
        render_template(
            "index.html"
        ),
        404
    )


@app.errorhandler(500)
def internal_server_error(error):

    return (
        "Internal Server Error",
        500
    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    init_db()

    app.run(
        debug=True
    )

