from fastapi import FastAPI
from pydantic import BaseModel

from agents import (
    summarizer_agent,
    risk_agent,
    recommendation_agent
)

from posture import analyze_posture
from rag import retrieve_guideline

app = FastAPI()


class AssessmentInput(BaseModel):
    patient_id: str
    symptoms: str
    transcript: str
    goal: str


@app.get("/")
def home():
    return {
        "message": "AI Physiotherapy Clinical Copilot Running"
    }


@app.post("/assessment")
def generate_assessment(data: AssessmentInput):

    summary = summarizer_agent(
        data.symptoms,
        data.transcript
    )

    risk = risk_agent(data.symptoms)

    posture = analyze_posture()

    guideline = retrieve_guideline(data.symptoms)

    recommendations = recommendation_agent(
        risk["risk_level"]
    )

    report = {
        "patient_id": data.patient_id,
        "summary": summary,
        "risk_score": risk["risk_score"],
        "risk_level": risk["risk_level"],
        "posture_issues": posture["issues"],
        "retrieved_guideline": guideline,
        "recommendations": recommendations
    }

    return report