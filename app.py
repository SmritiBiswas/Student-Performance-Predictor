import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

# Page Config
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-image: radial-gradient(
        circle farthest-corner at 50% 52.5%,
        rgba(14,53,92,1) 0%,
        rgba(16,14,72,1) 90%
    );
    background-attachment: fixed;
}

/* Title */
h1 {
    text-align: center;
    color: white;
}

/* Buttons */
.stButton > button {
    width: 100%;
    height: 3em;
    border-radius: 12px;
    font-size: 18px;
    font-weight: bold;
    background: linear-gradient(90deg, #3B82F6, #6366F1);
    color: white;
    border: none;
}

/* Result Card */
.result-card {
    padding: 20px;
    border-radius: 15px;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.15);
}

/* Metric Card */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 15px;
    backdrop-filter: blur(12px);
}

/* Select Boxes */
div[data-baseweb="select"] > div {
    background-color: #F1DEDE !important;
    color: #222 !important;
    border-radius: 10px;
}
/* Dropdown Arrow */
div[data-baseweb="select"] svg {
    fill: black !important;
}

/* Selected Text */
div[data-baseweb="select"] span {
    color: #222 !important;
}

/* Cursor */
div[data-baseweb="select"] input {
    color: #222 !important;
    caret-color: black !important;
}

/* Dropdown Options */
ul[role="listbox"] {
    background-color: white !important;
}

ul[role="listbox"] li {
    color: black !important;
}
/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.25);
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🎯 Project Overview")

st.sidebar.success("""
AI-Powered Student Performance Predictor

✅ Random Forest Model
✅ 91% R² Accuracy
✅ Streamlit Dashboard
✅ Personalized Recommendations
""")

# Title
st.markdown("""
<h1>🎓 Student Performance Predictor</h1>

<p style='text-align:center;font-size:18px;color:gray;'>
Predict student performance and receive personalized insights instantly.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Input Section
left, center, right = st.columns([1, 5, 1])

with center:

    gender = st.selectbox(
        "Gender",
        ["female", "male"]
    )

    race = st.selectbox(
        "Race/Ethnicity",
        ["group A", "group B", "group C", "group D", "group E"]
    )

    education = st.selectbox(
        "Parental Education",
        [
            "bachelor's degree",
            "some college",
            "master's degree",
            "associate's degree",
            "high school",
            "some high school"
        ]
    )

    lunch = st.selectbox(
        "Lunch",
        ["standard", "free/reduced"]
    )

    test_prep = st.selectbox(
        "Test Preparation",
        ["none", "completed"]
    )

    math_score = st.slider("Math Score", 0, 100, 50)

    reading_score = st.slider("Reading Score", 0, 100, 50)

    predict_btn = st.button("Predict Performance")

# Predict Button
if predict_btn:

    input_data = pd.DataFrame({
        "gender": [gender],
        "race/ethnicity": [race],
        "parental level of education": [education],
        "lunch": [lunch],
        "test preparation course": [test_prep],
        "math score": [math_score],
        "reading score": [reading_score]
    })

    prediction = model.predict(input_data)[0]

    st.markdown("### 📋 Student Details")

    st.markdown(f"""
    <div class="result-card">
        <b>Gender:</b> {gender}<br>
        <b>Race:</b> {race}<br>
        <b>Education:</b> {education}<br>
        <b>Lunch:</b> {lunch}<br>
        <b>Test Prep:</b> {test_prep}<br>
        <b>Math Score:</b> {math_score}<br>
        <b>Reading Score:</b> {reading_score}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if prediction >= 80:
        st.success("🌟 Excellent - PASS")
        st.balloons()
        recommendation = "Keep up the excellent work!"

    elif prediction >= 60:
        st.success("✅ Good - PASS")
        recommendation = "A little more practice can improve your score."

    elif prediction >= 40:
        st.warning("⚠️ Average - PASS")
        recommendation = "Focus on weak subjects and practice regularly."

    else:
        st.error("❌ FAIL")
        recommendation = "Increase study hours and complete practice tests."

    st.metric(
        label="Predicted Writing Score",
        value=f"{prediction:.2f}/100"
    )

    st.progress(int(prediction))

    st.info(f"📌 Recommendation: {recommendation}")

# Footer
st.markdown("---")
st.caption("Developed by Smriti Biswas | Machine Learning Project")