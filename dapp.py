import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("diabetes_model.pkl", "rb"))

st.set_page_config(page_title="Diabetes Risk Predictor", page_icon="🩺", layout="centered")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .stApp {
        background: #000000;
        background-image:
            radial-gradient(ellipse at 20% 50%, rgba(120, 40, 200, 0.15) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 20%, rgba(0, 150, 255, 0.1) 0%, transparent 50%),
            radial-gradient(ellipse at 60% 80%, rgba(200, 40, 120, 0.1) 0%, transparent 50%);
        min-height: 100vh;
    }
    .glow-title {
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(135deg, #fff 0%, #a78bfa 50%, #60a5fa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        filter: drop-shadow(0 0 30px rgba(167, 139, 250, 0.5));
        line-height: 1.2;
    }
    .glow-sub {
        text-align: center;
        color: #555;
        font-size: 1rem;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    .tag-row {
        display: flex;
        justify-content: center;
        gap: 0.5rem;
        margin-bottom: 2rem;
        flex-wrap: wrap;
    }
    .tag {
        background: rgba(167, 139, 250, 0.1);
        border: 1px solid rgba(167, 139, 250, 0.2);
        color: #a78bfa;
        font-size: 0.75rem;
        padding: 0.3rem 0.9rem;
        border-radius: 20px;
    }
    .section-title {
        font-size: 1rem;
        font-weight: 700;
        color: white;
        letter-spacing: 0.05em;
        margin-bottom: 0.3rem;
    }
    .section-sub {
        font-size: 0.8rem;
        color: #555;
        margin-bottom: 1.5rem;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 24px;
        padding: 2.5rem;
        box-shadow:
            0 0 40px rgba(120, 40, 200, 0.1),
            0 0 80px rgba(0, 150, 255, 0.05),
            inset 0 1px 0 rgba(255,255,255,0.05);
        margin-bottom: 1.5rem;
    }
    .section-label {
        font-size: 0.7rem;
        letter-spacing: 0.2em;
        color: #444;
        text-transform: uppercase;
        margin-bottom: 1.5rem;
    }
    div[data-testid="stNumberInput"] label {
        color: #888 !important;
        font-size: 0.85rem !important;
        font-weight: 400 !important;
    }
    div[data-testid="stNumberInput"] input {
        background: white !important;
        color: black !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 12px !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
    }
    div[data-testid="stSelectbox"] label {
        color: #888 !important;
        font-size: 0.85rem !important;
    }
    .stButton>button {
        background: linear-gradient(135deg, #7c3aed, #3b82f6) !important;
        color: white !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        border-radius: 12px !important;
        padding: 0.8rem 2rem !important;
        border: none !important;
        width: 100% !important;
        margin-top: 1.5rem !important;
        box-shadow: 0 0 30px rgba(124, 58, 237, 0.4) !important;
        letter-spacing: 0.05em !important;
    }
    .result-high {
        background: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        color: #fca5a5;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 0 30px rgba(239, 68, 68, 0.15);
        margin-top: 1rem;
    }
    .result-medium {
        background: rgba(251, 191, 36, 0.1);
        border: 1px solid rgba(251, 191, 36, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        color: #fde68a;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 0 30px rgba(251, 191, 36, 0.15);
        margin-top: 1rem;
    }
    .result-low {
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        color: #86efac;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 0 30px rgba(34, 197, 94, 0.15);
        margin-top: 1rem;
    }
    .divider {
        border: none;
        border-top: 1px solid rgba(255,255,255,0.05);
        margin: 2rem 0;
    }
    .footer {
        text-align: center;
        color: #333;
        font-size: 0.78rem;
        margin-top: 3rem;
        padding-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="glow-title">🩺 Diabetes Risk<br>Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="glow-sub">Lifestyle + Clinical Assessment · Powered by Machine Learning</div>', unsafe_allow_html=True)

st.markdown('''
    <div class="tag-row">
        <span class="tag">✦ Lifestyle Check</span>
        <span class="tag">✦ Clinical Check</span>
        <span class="tag">✦ ML Powered</span>
        <span class="tag">✦ Healthcare AI</span>
    </div>
''', unsafe_allow_html=True)

# ── SECTION 1: Lifestyle Questions ──
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⬡ &nbsp; Section 1 — Lifestyle Assessment</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Answer honestly — no blood test needed!</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    overweight = st.selectbox("⚖️ Are you overweight?", ["No", "Yes"])
    family_history = st.selectbox("👨‍👩‍👧 Family history of diabetes?", ["No", "Yes"])
    physical_activity = st.selectbox("🏃 Physical activity level?", ["Active", "Moderate", "Inactive"])

with col2:
    high_sugar = st.selectbox("🍬 Do you eat high sugar food regularly?", ["No", "Yes"])
    thirsty = st.selectbox("💧 Do you feel thirsty frequently?", ["No", "Yes"])
    urinate = st.selectbox("🚽 Do you urinate frequently?", ["No", "Yes"])

st.markdown('</div>', unsafe_allow_html=True)

# ── SECTION 2: Clinical Inputs ──
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⬡ &nbsp; Section 2 — Clinical Assessment</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Enter your basic health measurements</div>', unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    bmi = st.number_input("⚖️ BMI", min_value=0.0, max_value=70.0, value=25.0)
    age = st.number_input("🎂 Age", min_value=1, max_value=120, value=25)

with col4:
    blood_pressure = st.number_input("💉 Blood Pressure", min_value=0, max_value=200, value=70)

st.markdown('</div>', unsafe_allow_html=True)

# ── PREDICT BUTTON ──
if st.button("✦ Predict My Risk"):

    # --- Lifestyle Score ---
    lifestyle_score = 0
    if overweight == "Yes": lifestyle_score += 2
    if family_history == "Yes": lifestyle_score += 2
    if physical_activity == "Inactive": lifestyle_score += 2
    elif physical_activity == "Moderate": lifestyle_score += 1
    if high_sugar == "Yes": lifestyle_score += 1
    if thirsty == "Yes": lifestyle_score += 1
    if urinate == "Yes": lifestyle_score += 1
    # Max lifestyle score = 9, normalize to 10
    lifestyle_score = min(lifestyle_score, 10)

    # --- ML Model Prediction ---
    # Use median values for missing inputs
    glucose = 120  # median
    pregnancies = 3
    skin_thickness = 20
    insulin = 80
    dpf = 0.5

    input_data = np.array([[pregnancies, glucose, blood_pressure,
                            skin_thickness, insulin, bmi, dpf, age]])
    ml_prediction = model.predict(input_data)[0]
    ml_proba = model.predict_proba(input_data)[0][1]  # probability of diabetes

    # --- Combined Risk Score ---
    # 50% lifestyle + 50% ML probability
    combined_score = (lifestyle_score / 10 * 0.5) + (ml_proba * 0.5)
    combined_percent = round(combined_score * 100)

    # --- Show Results ---
    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown(f"""
        <div style='text-align:center; color:#888; font-size:0.8rem; 
        letter-spacing:0.1em; text-transform:uppercase; margin-bottom:0.5rem;'>
        Overall Diabetes Risk Score
        </div>
        <div style='text-align:center; font-size:4rem; font-weight:900; 
        background: linear-gradient(135deg, #a78bfa, #60a5fa);
        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
        margin-bottom:0.5rem;'>
        {combined_percent}%
        </div>
    """, unsafe_allow_html=True)

    if combined_percent >= 60:
        st.markdown('''
            <div class="result-high">
                ⚠️ High Risk Detected<br>
                <span style="font-weight:300; font-size:0.9rem; color:#f87171;">
                You are at high risk of Diabetes. Please consult a doctor immediately!
                </span>
            </div>
        ''', unsafe_allow_html=True)
    elif combined_percent >= 35:
        st.markdown('''
            <div class="result-medium">
                ⚡ Moderate Risk Detected<br>
                <span style="font-weight:300; font-size:0.9rem; color:#fcd34d;">
                You have a moderate risk. Consider lifestyle changes and consult a doctor.
                </span>
            </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown('''
            <div class="result-low">
                ✅ Low Risk Detected<br>
                <span style="font-weight:300; font-size:0.9rem; color:#4ade80;">
                You are at low risk of Diabetes. Keep maintaining a healthy lifestyle!
                </span>
            </div>
        ''', unsafe_allow_html=True)

    # Breakdown
    st.markdown(f"""
        <div style='display:flex; justify-content:center; gap:2rem; margin-top:1.5rem;'>
            <div style='text-align:center;'>
                <div style='color:#a78bfa; font-size:1.5rem; font-weight:700;'>{lifestyle_score}/10</div>
                <div style='color:#555; font-size:0.75rem;'>Lifestyle Score</div>
            </div>
            <div style='text-align:center;'>
                <div style='color:#60a5fa; font-size:1.5rem; font-weight:700;'>{round(ml_proba*100)}%</div>
                <div style='color:#555; font-size:0.75rem;'>ML Model Score</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown('''
    <div class="footer">
        Built with ❤️ &nbsp;·&nbsp; Lifestyle + ML Assessment &nbsp;·&nbsp; Random Forest &nbsp;·&nbsp; Streamlit
    </div>
''', unsafe_allow_html=True)