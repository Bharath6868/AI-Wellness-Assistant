import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Healthify – AI Wellness Assistant",
    layout="wide"
)

# GLOBAL STYLING
st.markdown("""
<style>

/* Main app background */
.stApp {
    background: linear-gradient(135deg, #020024, #090979, #00d4ff);
    background-attachment: fixed;
    color: #ffffff;
}

/* Section container */
.section {
    background: rgba(0, 0, 0, 0.55);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.6);
}

/* Header */
.header h1 {
    font-size: 3rem;
    color: #7CFFCB;
}
.header h4 {
    color: #E0F7FA;
}
.header p {
    color: #C7D2FE;
    font-size: 1.1rem;
}

/* Card style */
.card {
    background: linear-gradient(145deg, #111827, #1f2933);
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 6px 20px rgba(0,0,0,0.6);
    color: #F9FAFB;
}

/* Inputs */
input, select, .stNumberInput>div>input {
    background-color: #1f2937 !important;  /* slightly lighter dark */
    color: #FFFFFF !important;             /* white text */
    border-radius: 10px !important;
    padding: 5px;
    font-weight: bold;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #22c55e, #4ade80);
    color: #022c22;
    font-size: 1.1rem;
    font-weight: bold;
    padding: 0.6em 2em;
    border-radius: 14px;
    border: none;
}

/* Section titles */
h2 {
    color: #FACC15;
}

</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="section header" style="text-align:center;">
    <h1>🌿 Healthify</h1>
    <h4>Your AI Wellness Assistant</h4>
    <p>Personalized Fitness • Nutrition • Mental Health • Sleep</p>
</div>
""", unsafe_allow_html=True)

# USER INPUT SECTION
st.markdown("""
<div class="section">
    <h2>👤 Personal Details</h2>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    age = st.number_input("Age", 10, 100, step=1)
with col2:
    weight = st.number_input("Weight (kg)", 20, 200, step=1)
with col3:
    goal = st.selectbox(
        "Health Goal",
        ["Weight Loss", "Muscle Gain", "Stress Reduction", "General Wellness"]
    )

# WELLNESS CARDS
st.markdown("""
<div class="section">
    <h2>🧘 Wellness Areas</h2>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("<div class='card'>🏃<br><b>Fitness</b><br>Smart workout planning</div>", unsafe_allow_html=True)
with c2:
    st.markdown("<div class='card'>🥗<br><b>Nutrition</b><br>Personalized diet plans</div>", unsafe_allow_html=True)
with c3:
    st.markdown("<div class='card'>🧠<br><b>Mental Health</b><br>Stress & mindfulness</div>", unsafe_allow_html=True)
with c4:
    st.markdown("<div class='card'>😴<br><b>Sleep</b><br>Better rest guidance</div>", unsafe_allow_html=True)

# ACTION BUTTON
st.markdown("<br>", unsafe_allow_html=True)
if st.button("🌟 Generate My Wellness Plan"):
    recommendation = ""
    
    if goal == "Weight Loss":
        recommendation = f"🏋️‍♂️ Fitness: 30-45 mins cardio 5x/week\n🥗 Nutrition: Calorie deficit diet, high protein\n🧘 Mental Health: Meditation 10 mins daily\n😴 Sleep: 7-8 hours nightly"
    elif goal == "Muscle Gain":
        recommendation = f"🏋️‍♂️ Fitness: Strength training 4-5x/week\n🥗 Nutrition: High protein, balanced macros\n🧘 Mental Health: Stress management exercises\n😴 Sleep: 8 hours for recovery"
    elif goal == "Stress Reduction":
        recommendation = f"🏋️‍♂️ Fitness: Light cardio 3x/week\n🥗 Nutrition: Balanced diet with magnesium & vitamin B\n🧘 Mental Health: Daily meditation & yoga\n😴 Sleep: 7-9 hours, maintain routine"
    else:  # General Wellness
        recommendation = f"🏋️‍♂️ Fitness: Mix of cardio & strength 3-4x/week\n🥗 Nutrition: Balanced diet, hydration\n🧘 Mental Health: Journaling & mindfulness\n😴 Sleep: 7-8 hours"

    st.markdown(f"""
    <div class="section">
        <h2>📊 Your Personalized Wellness Recommendations</h2>
        <pre style="color:#A5B4FC; font-size:1rem;">{recommendation}</pre>
    </div>
    """, unsafe_allow_html=True)
