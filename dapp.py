import streamlit as st
import pickle
import numpy as np

model = pickle.load(open(r"C:\Users\gnana\diabetes_model.pkl", "rb"))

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
        font-size: 3.5rem;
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

    .section-label {
        font-size: 0.7rem;
        letter-spacing: 0.2em;
        color: #444;
        text-transform: uppercase;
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
        backdrop-filter: blur(20px);
        margin-bottom: 1.5rem;
    }

    div[data-testid="stNumberInput"] label {
        color: #888 !important;
        font-size: 0.85rem !important;
        font-weight: 400 !important;
        letter-spacing: 0.05em !important;
    }

    div[data-testid="stNumberInput"] input {
        background: white !important;
        color: black !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 12px !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        padding: 0.6rem !important;
    }

    div[data-testid="stNumberInput"] input:focus {
        border: 1px solid rgba(167, 139, 250, 0.5) !important;
        box-shadow: 0 0 20px rgba(167, 139, 250, 0.1) !important;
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

    .stButton>button:hover {
        box-shadow: 0 0 50px rgba(124, 58, 237, 0.7) !important;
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

    .footer {
        text-align: center;
        color: #333;
        font-size: 0.78rem;
        margin-top: 3rem;
        padding-bottom: 2rem;
        letter-spacing: 0.05em;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="glow-title">🩺 Diabetes Risk<br>Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="glow-sub">Powered by Machine Learning · Random Forest Model</div>', unsafe_allow_html=True)

# Tags
st.markdown('''
    <div class="tag-row">
        <span class="tag">✦ Machine Learning</span>
        <span class="tag">✦ Random Forest</span>
        <span class="tag">✦ Healthcare AI</span>
        <span class="tag">✦ 76% Accuracy</span>
    </div>
''', unsafe_allow_html=True)

# Glass card with inputs directly — no empty box!
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">⬡ &nbsp; Patient Health Details</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    glucose = st.number_input("🍬 Glucose Level", min_value=0, max_value=300, value=120)
    bmi = st.number_input("⚖️ BMI", min_value=0.0, max_value=70.0, value=25.0)

with col2:
    blood_pressure = st.number_input("💉 Blood Pressure", min_value=0, max_value=200, value=70)
    age = st.number_input("🎂 Age", min_value=1, max_value=120, value=25)

# Hidden values
pregnancies = 3
skin_thickness = 20
insulin = 80
dpf = 0.5

if st.button("✦ Predict My Risk"):
    input_data = np.array([[pregnancies, glucose, blood_pressure,
                            skin_thickness, insulin, bmi, dpf, age]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.markdown('''
            <div class="result-high">
                ⚠️ High Risk Detected<br>
                <span style="font-weight:300; font-size:0.9rem; color:#f87171;">
                This person is likely to have Diabetes. Please consult a doctor immediately.
                </span>
            </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown('''
            <div class="result-low">
                ✅ Low Risk Detected<br>
                <span style="font-weight:300; font-size:0.9rem; color:#4ade80;">
                This person is unlikely to have Diabetes. Keep maintaining a healthy lifestyle!
                </span>
            </div>
        ''', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown('''
    <div class="footer">
        Built with ❤️ &nbsp;·&nbsp; Pima Indians Dataset &nbsp;·&nbsp; Random Forest &nbsp;·&nbsp; Streamlit
    </div>
''', unsafe_allow_html=True)