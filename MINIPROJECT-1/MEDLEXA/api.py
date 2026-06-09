from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from retriever import search
from generator import generate_answer
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    query: str
    context: str


def extract_age(text):
    match = re.search(r'age:\s*(\d+)', text.lower())
    if match:
        return int(match.group(1))
    return 0


@app.post("/ask")
def ask(q: Query):

    results = search(q.query)

    if not results:
        return {
            "answer": "Insufficient medical information found.",
            "sources": []
        }

    ai_answer = generate_answer(q.query, results)

    context = q.context.lower()
    age = extract_age(context)

    fever = "fever" in context
    diabetes = "diabetes" in context
    hypertension = "hypertension" in context

    risk = "Low"
    recommendation = "Maintain hydration and monitor symptoms."

    # Age based risk
    if age >= 60:
        risk = "Moderate"
        recommendation = "Senior patient should be monitored carefully."

    # Condition based risk
    if fever:
        risk = "Moderate"
        recommendation = "Persistent fever should be clinically evaluated."

    if diabetes:
        risk = "Moderate"
        recommendation = "Monitor blood sugar regularly."

    if hypertension:
        risk = "Moderate"
        recommendation = "Monitor blood pressure and avoid stress."

    # Combined risks
    if age >= 60 and fever:
        risk = "High"
        recommendation = "Older patient with fever should seek doctor review."

    if diabetes and fever:
        risk = "High"
        recommendation = "Diabetic patient with fever may require urgent care."

    if hypertension and age >= 60:
        risk = "High"
        recommendation = "Older hypertensive patient requires close monitoring."

    if diabetes and hypertension and fever:
        risk = "Very High"
        recommendation = "Multiple comorbidities with fever. Immediate consultation advised."

    final_answer = f"""
Risk Level: {risk}

Patient Context Summary:
Age: {age}

Clinical Insight:
{ai_answer}

Recommendation:
{recommendation}
"""

    sources = [f"{r['topic']} ({r['section']})" for r in results]

    return {
        "answer": final_answer,
        "sources": sources
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)