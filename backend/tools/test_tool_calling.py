import os
import json
from dotenv import load_dotenv
from groq import Groq

from tools.travel_tools import search_destinations, calculate_budget

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_destinations",
            "description": "Find tourist attractions in a destination",
            "parameters": {
                "type": "object",
                "properties": {
                    "destination": {"type": "string"}
                },
                "required": ["destination"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_budget",
            "description": "Calculate total travel expenses",
            "parameters": {
                "type": "object",
                "properties": {
                    "hotel_cost": {"type": "number"},
                    "food_cost": {"type": "number"},
                    "transport_cost": {"type": "number"},
                    "activity_cost": {"type": "number"}
                },
                "required": [
                    "hotel_cost",
                    "food_cost",
                    "transport_cost",
                    "activity_cost"
                ]
            }
        }
    }
]

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Calculate my travel budget: hotel 5000, food 2000, transport 1500, activities 1000."
        }
    ],
    tools=tools,
    tool_choice="auto"
)

message = response.choices[0].message

if message.tool_calls:
    for tool_call in message.tool_calls:
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "search_destinations":
            result = search_destinations(**arguments)

        elif function_name == "calculate_budget":
            result = calculate_budget(**arguments)

        else:
            result = {"error": "Unknown tool"}

        print("Tool called:", function_name)
        print("Tool result:", result)

else:
    print(message.content)