import streamlit as st
import requests

st.set_page_config(
    page_title="AI Physiotherapy Clinical Copilot",
    layout="wide"
)

st.title("AI-Powered Physiotherapy Clinical Copilot")

st.markdown("---")

st.subheader("Patient Information")

patient_id = st.text_input("Patient ID")

goal = st.text_input("Patient Goal")

st.markdown("---")

st.subheader("Symptoms")

symptoms = st.text_area(
    "Enter Symptoms",
    height=100
)

st.markdown("---")

st.subheader("Voice Transcript")

transcript = st.text_area(
    "Consultation Transcript",
    height=100
)

st.markdown("---")

st.subheader("Posture Images")

front_image = st.file_uploader(
    "Upload Front Image",
    type=["jpg", "png"]
)

side_image = st.file_uploader(
    "Upload Side Image",
    type=["jpg", "png"]
)

st.markdown("---")

if st.button("Generate Assessment"):

    response = requests.post(
        "http://127.0.0.1:8000/assessment",
        json={
            "patient_id": patient_id,
            "symptoms": symptoms,
            "transcript": transcript,
            "goal": goal
        }
    )

    report = response.json()

    st.success("Assessment Generated")

    st.subheader("Summary Agent")
    st.info(report["summary"])

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Risk Assessment")
        st.metric(
            "Risk Score",
            report["risk_score"]
        )
        st.write(
            f"Risk Level: {report['risk_level']}"
        )

    with col2:
        st.subheader("Posture Analysis")
        for issue in report["posture_issues"]:
            st.write(f"• {issue}")

    st.markdown("---")

    st.subheader("Retrieved Clinical Guideline")

    st.success(
        report["retrieved_guideline"]
    )

    st.markdown("---")

    st.subheader("Recommendations")

    for rec in report["recommendations"]:
        st.write(f"• {rec}")

    st.markdown("---")

    st.subheader("Final Structured Report")

    st.json(report)