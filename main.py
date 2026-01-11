from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class RefineRequest(BaseModel):
    text: Optional[str] = ""
    images: Optional[List[str]] = []
    documents: Optional[List[str]] = []

@app.post("/refine")
async def refine(data: RefineRequest):
    text = data.text or ""

    input_types = []
    if text:
        input_types.append("text")
    if data.images:
        input_types.append("image")
    if data.documents:
        input_types.append("document")

    refined = {
        "meta": {
            "input_types": input_types,
            "confidence": 0.8,
            "warnings": []
        },
        "product_intent": extract_intent(text),
        "functional_requirements": extract_requirements(text),
        "technical_constraints": [],
        "expected_outputs": [],
        "assumptions": [],
        "missing_information": []
    }

    validate(refined)
    return refined


def extract_intent(text):
    if "app" in text.lower():
        return "Build a software application"
    return "Unknown intent"


def extract_requirements(text):
    reqs = []
    if "track" in text.lower():
        reqs.append("Tracking feature")
    if "remind" in text.lower():
        reqs.append("Reminder system")
    return reqs


def validate(refined):
    if not refined["product_intent"]:
        refined["missing_information"].append("Product intent")
