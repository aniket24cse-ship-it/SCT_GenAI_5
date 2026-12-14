import json
import os
from typing import List
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

# Replace with your actual Gemini API key when running locally or in Colab
os.environ["GEMINI_API_KEY"] = "YOUR_GEMINI_API_KEY"


class ActionItem(BaseModel):
    priority: int = Field(..., ge=1)
    task: str = Field(..., min_length=1)
    deliverable: str = Field(..., min_length=1)


class ResearchPlan(BaseModel):
    topic: str
    key_insights: List[str]
    action_items: List[ActionItem]
    evaluation_criteria: List[str]
    conclusion: str


def get_candidate_models(client: genai.Client) -> List[str]:
    models: List[str] = []
    for m in client.models.list():
        name = getattr(m, "name", "") or ""
        clean_name = name.replace("models/", "")
        actions = (
            getattr(m, "supported_actions", None)
            or getattr(m, "supported_generation_methods", None)
            or []
        )
        if "gemini" in clean_name.lower() and ("generateContent" in actions or not actions):
            if clean_name not in models:
                models.append(clean_name)

    for fb in ["gemini-2.5-flash", "gemini-2.5-flash-lite"]:
        if fb not in models:
            models.append(fb)
    return models


def run_task05_agent(topic: str) -> dict:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "YOUR_GEMINI_API_KEY":
        raise ValueError("Valid GEMINI_API_KEY is missing.")

    client = genai.Client(api_key=api_key)
    prompt = (
        f"Create a structured technical brief and execution plan for the topic below. "
        f"Include concise key insights, prioritized action items with concrete deliverables, "
        f"evaluation criteria, and a short conclusion:\n\nTopic: {topic}"
    )

    candidate_models = get_candidate_models(client)
    response = None
    used_model = None
    last_err = None

    for model_name in candidate_models:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=ResearchPlan.model_json_schema(),
                    temperature=0.2,
                ),
            )
            used_model = model_name
            break
        except Exception as err:
            last_err = err

    if response is None:
        raise RuntimeError(f"All candidate models failed. Last error: {last_err}")

    validated = ResearchPlan.model_validate_json(response.text)
    result = validated.model_dump(mode="json")
    result["model_used"] = used_model
    return result


if __name__ == "__main__":
    sample_topic = (
        "Designing reliable, schema-validated GenAI agents with observable outputs and fallback models."
    )
    output = run_task05_agent(sample_topic)
    print(json.dumps(output, indent=2))

    with open("task05_output.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
      
