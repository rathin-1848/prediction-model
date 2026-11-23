"""Streamlit frontend for the user's custom gradient descent model."""

import json
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Student Marks Predictor | ML Demo",
    page_icon="🎓",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {padding-top: 2.7rem; max-width: 830px;}
        .eyebrow {letter-spacing: .14em; text-transform: uppercase;
                  font-size: .72rem; font-weight: 700; color: #a78bfa;}
        .subtitle {color: #94a3b8; margin-top: -.5rem;}
        .result {
            border: 1px solid rgba(167,139,250,.25);
            background: linear-gradient(135deg, rgba(124,58,237,.18),rgba(14,165,233,.1));
            border-radius: 18px; padding: 25px 26px; margin: 1.2rem 0;
        }
        .result-label {font-size: .85rem; color: #c4b5fd; font-weight: 600;}
        .result-value {font-size: 2.65rem; font-weight: 800; margin-top: .35rem;}
        .result-foot {font-size: .86rem; opacity: .85;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data

def load_model():
    model_file = Path(__file__).resolve().parent / "model.json"
    with model_file.open("r", encoding="utf-8") as f:
        model = json.load(f)
    if len(model["weights"]) != 3:
        raise ValueError("The saved model must contain three weights")
    return model


model = load_model()

st.markdown('<div class="eyebrow">Machine Learning • From Scratch</div>', unsafe_allow_html=True)
st.title("🎓 Student Marks Predictor")
st.markdown(
    '<p class="subtitle">A free, online demo powered by your own Python gradient descent model.</p>',
    unsafe_allow_html=True,
)

with st.form("predict_form"):
    st.subheader("Enter student details")
    study_hours = st.number_input(
        "Study hours per day", min_value=0.0, value=5.0, step=0.5,
        help="Non-negative number of study hours."
    )
    attendance = st.number_input(
        "Attendance (%)", min_value=0.0, max_value=100.0,
        value=70.0, step=1.0
    )
    previous_marks = st.number_input(
        "Previous marks (out of 100)", min_value=0.0,
        max_value=100.0, value=60.0, step=1.0
    )
    predict_clicked = st.form_submit_button("✨ Predict final marks", use_container_width=True)

if predict_clicked:
    inputs = [study_hours, attendance, previous_marks]
    prediction = float(model["bias"])
    for j in range(3):
        prediction += float(model["weights"][j]) * inputs[j]

    # Preserve the output clamping from the supplied train.py
    prediction = max(0.0, min(100.0, prediction))
    st.markdown(
        f'<div class="result"><div class="result-label">PREDICTED FINAL MARKS</div>'
        f'<div class="result-value">{prediction:.2f} / 100</div>'
        f'<div class="result-foot">Prediction from your saved model parameters</div></div>',
        unsafe_allow_html=True,
    )

st.info(
    "Educational demo only: the uploaded model was trained on 8 of 10 small, "
    "hand-written example records. These predictions are not dependable "
    "for real students or academic decisions.",
    icon="ℹ️",
)

with st.expander("🔬 How does this ML model work?"):
    st.write(
        "This is a hand-written linear regression model trained using gradient descent. "
        "Training happens separately in train.py. This app loads model.json "
        "and calculates a prediction without retraining."
    )
    st.code("prediction = bias + w1*hours + w2*attendance + w3*previous_marks", language="python")
    st.write(f"Training examples: {model['training_samples']} | Epochs: {model['epochs']:,}")

st.caption("Python • Streamlit • Custom gradient descent • No paid API or database")
