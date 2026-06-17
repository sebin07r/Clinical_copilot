guidelines = [
    "Core strengthening improves spinal stability.",
    "Poor posture contributes to chronic back pain.",
    "Stretching improves flexibility and mobility."
]


def retrieve_guideline(symptoms):

    symptoms = symptoms.lower()

    if "back" in symptoms:
        return guidelines[0]

    if "posture" in symptoms:
        return guidelines[1]

    return guidelines[2]