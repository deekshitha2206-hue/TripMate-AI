
from pydantic import BaseModel, Field
from typing import List
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class TravelPlan(BaseModel):
    destination: str
    summary: str
    places_to_visit: List[str]
    estimated_budget: float = Field(gt=0)
    recommendations: List[str]


response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": """
            You are TripMate AI, a travel planning assistant.

            Return a valid JSON object with exactly these fields:
            destination: string
            summary: string
            places_to_visit: list of strings
            estimated_budget: number
            recommendations: list of strings

            Do not use any other field names.
            """
        },
        {
            "role": "user",
            "content": "Create a 2-day Goa travel plan with an estimated budget of 9500 rupees. Return the result in JSON format."
        }
    ],
    response_format={
        "type": "json_object"
    }
)

raw_response = response.choices[0].message.content

print("Raw AI Response:")
print(raw_response)

plan_data = TravelPlan.model_validate_json(raw_response)

print("\nStructured Travel Plan:")
print(plan_data.model_dump_json(indent=2))
