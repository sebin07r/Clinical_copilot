def summarizer_agent(symptoms, transcript):
    return f"""
Patient reports:
{symptoms}

Additional Notes:
{transcript}
"""


def risk_agent(symptoms):

    symptoms = symptoms.lower()

    if "severe" in symptoms:
        return {
            "risk_score": 8,
            "risk_level": "High"
        }

    elif "pain" in symptoms:
        return {
            "risk_score": 5,
            "risk_level": "Medium"
        }

    return {
        "risk_score": 2,
        "risk_level": "Low"
    }


def recommendation_agent(risk_level):

    if risk_level == "High":
        return [
            "Immediate physiotherapy consultation",
            "Mobility assessment",
            "Core strengthening exercises"
        ]

    elif risk_level == "Medium":
        return [
            "Schedule physiotherapy assessment",
            "Stretching exercises"
        ]

    return [
        "Maintain exercise routine"
    ]