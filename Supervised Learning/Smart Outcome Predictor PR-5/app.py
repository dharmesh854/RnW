import json
from datetime import date
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# ---------------------------------------------------------
# Page setup
# ---------------------------------------------------------
st.set_page_config(
    page_title="Smart Outcome Predictor",
    page_icon="🎓",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
ARTIFACT_DIR = BASE_DIR / "artifacts"
CLASS_MODEL_PATH = ARTIFACT_DIR / "classification_model.pkl"
REG_MODEL_PATH = ARTIFACT_DIR / "regression_model.pkl"
METADATA_PATH = ARTIFACT_DIR / "model_metadata.json"


@st.cache_resource
def load_models():
    """Load the trained Scikit-learn pipelines and model metadata."""
    if not CLASS_MODEL_PATH.exists() or not REG_MODEL_PATH.exists() or not METADATA_PATH.exists():
        return None

    class_model = joblib.load(CLASS_MODEL_PATH)
    reg_model = joblib.load(REG_MODEL_PATH)
    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    return class_model, reg_model, metadata


st.title("🎓 Smart Outcome Predictor")
st.caption("Ensemble Machine Learning | Student Course Completion & Performance Prediction")

loaded = load_models()

if loaded is None:
    st.error(
        "Trained model files were not found. First run the complete Jupyter Notebook "
        "from top to bottom, including the final 'Export Best Models' cell. "
        "This will create the required files inside the artifacts/ folder."
    )
    st.code(
        "Smart_Outcome_Predictor/\n"
        "├── app.py\n"
        "├── artifacts/\n"
        "│   ├── classification_model.pkl\n"
        "│   ├── regression_model.pkl\n"
        "│   └── model_metadata.json\n"
        "└── requirements.txt",
        language="text"
    )
    st.stop()

classification_model, regression_model, metadata = loaded
feature_columns = metadata["feature_columns"]
categorical_options = metadata["categorical_options"]
numeric_defaults = metadata["numeric_defaults"]
numeric_min = metadata["numeric_min"]
numeric_max = metadata["numeric_max"]

st.success("Trained models loaded successfully.")
info1, info2 = st.columns(2)
info1.metric("Completion model", metadata["classification_model_name"])
info2.metric("Final score model", metadata["regression_model_name"])

st.markdown("---")
st.subheader("Enter Student Information")
st.write(
    "Enter the student's demographic, course and engagement details. "
    "The application will use the trained models to predict both outcomes."
)

# Input form
with st.form("student_input_form"):
    st.markdown("#### 👤 Student & Course Details")
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Age", min_value=1, max_value=100,
            value=int(round(numeric_defaults.get("age", 25))), step=1
        )
        country_region = st.selectbox(
            "Country / Region", categorical_options.get("country_region", ["Unknown"])
        )
        device_type = st.selectbox(
            "Device Type", categorical_options.get("device_type", ["Unknown"])
        )

    with col2:
        education_background = st.selectbox(
            "Education Background",
            categorical_options.get("education_background", ["Unknown"])
        )
        course_level = st.selectbox(
            "Course Level", categorical_options.get("course_level", ["Unknown"])
        )
        course_category = st.selectbox(
            "Course Category", categorical_options.get("course_category", ["Unknown"])
        )

    with col3:
        course_start_date = st.date_input(
            "Course Start Date", value=date(2024, 6, 1),
            min_value=date(2000, 1, 1), max_value=date(2100, 12, 31)
        )
        week_of_year = st.number_input(
            "Week of Year", min_value=1, max_value=53,
            value=int(round(numeric_defaults.get("week_of_year", 26))), step=1
        )

    st.markdown("#### 📚 Learning Engagement")
    col4, col5, col6 = st.columns(3)

    def numeric_input(label, key, step=1.0, min_value=None, max_value=None):
        default = float(numeric_defaults.get(key, 0))
        low = float(numeric_min.get(key, 0)) if min_value is None else min_value
        high = float(numeric_max.get(key, max(default, 1))) if max_value is None else max_value
        if high <= low:
            high = low + step
        default = min(max(default, low), high)
        return st.number_input(
            label, min_value=float(low), max_value=float(high),
            value=float(default), step=float(step), key=key
        )

    with col4:
        sessions = numeric_input("Sessions", "sessions")
        time_spent_hours = numeric_input("Time Spent (Hours)", "time_spent_hours", step=0.5)
        videos_watched = numeric_input("Videos Watched", "videos_watched")

    with col5:
        quiz_attempts = numeric_input("Quiz Attempts", "quiz_attempts")
        assignments_submitted = numeric_input("Assignments Submitted", "assignments_submitted")
        forum_posts = numeric_input("Forum Posts", "forum_posts")

    with col6:
        avg_quiz_score = numeric_input(
            "Average Quiz Score", "avg_quiz_score", step=0.5
        )
        attendance_rate = numeric_input(
            "Attendance Rate", "attendance_rate", step=0.01
        )

    submitted = st.form_submit_button("🔮 Predict Student Outcome", use_container_width=True)

if submitted:
    # Build the same feature structure used during model training.
    input_values = {
        "age": int(age),
        "country_region": country_region,
        "device_type": device_type,
        "education_background": education_background,
        "course_level": course_level,
        "course_category": course_category,
        "week_of_year": int(week_of_year),
        "sessions": sessions,
        "time_spent_hours": time_spent_hours,
        "videos_watched": videos_watched,
        "quiz_attempts": quiz_attempts,
        "assignments_submitted": assignments_submitted,
        "forum_posts": forum_posts,
        "avg_quiz_score": avg_quiz_score,
        "attendance_rate": attendance_rate,
        "course_start_year": course_start_date.year,
        "course_start_month": course_start_date.month,
        "course_start_day": course_start_date.day,
    }

    input_df = pd.DataFrame([input_values])

    # Match the exact feature order saved from notebook training.
    input_df = input_df.reindex(columns=feature_columns)

    try:
        completion_prediction = int(classification_model.predict(input_df)[0])
        final_score_prediction = float(regression_model.predict(input_df)[0])

        st.markdown("---")
        st.subheader("📊 Prediction Results")

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            if completion_prediction == 1:
                st.success("✅ Course Completion: Likely to Complete")
            else:
                st.warning("⚠️ Course Completion: At Risk of Not Completing")

            if hasattr(classification_model, "predict_proba"):
                probability = float(classification_model.predict_proba(input_df)[0][1])
                st.metric("Estimated Completion Probability", f"{probability:.1%}")
                st.progress(max(0.0, min(1.0, probability)))

        with result_col2:
            final_score_prediction = max(0.0, min(100.0, final_score_prediction))
            st.metric("Predicted Final Score", f"{final_score_prediction:.2f} / 100")
            st.progress(final_score_prediction / 100)

        st.info(
            "These are machine-learning estimates based on the information entered. "
            "They are decision-support predictions, not guaranteed outcomes."
        )

    except Exception as error:
        st.error(f"Prediction could not be generated: {error}")
        st.write("Check that the model files were exported from the latest version of the notebook.")

st.markdown("---")
st.caption("Smart Outcome Predictor | Supervised Learning Practical")

