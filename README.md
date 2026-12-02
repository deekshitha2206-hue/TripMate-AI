\# TripMate AI – Multi-Agent Travel Planning Assistant



\## Project Overview



TripMate AI is an AI-powered travel planning assistant built using a multi-agent architecture. It helps users generate personalized travel plans based on their destination, travel dates, budget, number of travelers, and interests.



The application uses AI agents to coordinate different travel-planning tasks and generate a structured travel itinerary.



\## Key Features



\- \*\*Destination Discovery:\*\* Suggests attractions based on the selected destination.

\- \*\*Budget Planning:\*\* Divides the travel budget into accommodation, food, transport, and activities.

\- \*\*Accommodation Suggestions:\*\* Provides accommodation options based on the available budget.

\- \*\*Itinerary Generation:\*\* Creates a day-wise travel itinerary.

\- \*\*Multi-Agent Workflow:\*\* Coordinates multiple specialized AI agents using LangGraph.

\- \*\*Structured Outputs:\*\* Uses Pydantic models for structured travel plans.

\- \*\*RAG Integration:\*\* Uses ChromaDB for travel knowledge retrieval.

\- \*\*Human-in-the-Loop:\*\* Supports approval workflows.

\- \*\*Security Checks:\*\* Includes basic prompt-injection and input security checks.

\- \*\*Error Handling and Evaluation:\*\* Includes workflow error handling and evaluation components.

\- \*\*REST API:\*\* Provides travel planning functionality through FastAPI.

\- \*\*Docker Support:\*\* Includes Docker configuration for containerization.



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| AI Model | Groq – Llama 3.3 70B |

| Agent Framework | LangGraph |

| API Framework | FastAPI |

| Data Validation | Pydantic |

| Retrieval-Augmented Generation | ChromaDB |

| Frontend | React, Vite |

| Containerization | Docker |

| Cloud Deployment | AWS ECS Fargate |

| Container Registry | Amazon ECR |

| Secret Management | AWS Secrets Manager |



\## Project Structure



```text

TripMate-AI/

│

├── backend/

│   ├── agents/

│   ├── schemas/

│   ├── tools/

│   ├── main.py

│   ├── requirements.txt

│   └── .gitignore

│

├── frontend/

│   ├── public/

│   ├── src/

│   └── package.json

│

├── data/

│   └── travel\_knowledge.txt

│

├── Dockerfile

├── .dockerignore

└── .gitignore

```



\## Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/deekshitha2206-hue/TripMate-AI.git

cd TripMate-AI

```



\### 2. Create a Python Virtual Environment



```bash

cd backend

python -m venv .venv

```



Activate it on Windows:



```cmd

.venv\\Scripts\\activate

```



\### 3. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure Environment Variables



Create a `.env` file inside the backend folder:



```env

GROQ\_API\_KEY=your\_groq\_api\_key

```



Replace the placeholder with your own Groq API key. Never commit this file to GitHub.



\### 5. Run the FastAPI Application



```bash

uvicorn main:app --reload

```



Open the following URLs:



\- API: http://127.0.0.1:8000/

\- Swagger Documentation: http://127.0.0.1:8000/docs



\## API Endpoint



\### POST /plan



Generates a travel plan based on the user's input.



Example request:



```json

{

&#x20; "destination": "Goa",

&#x20; "start\_date": "2026-12-15",

&#x20; "end\_date": "2026-12-18",

&#x20; "budget": 9500,

&#x20; "travelers": 2,

&#x20; "interests": \["Beaches", "History", "Nature"]

}

```



\## Docker



Build the Docker image from the project root:



```bash

docker build -t tripmate-ai .

```



Run the container:



```bash

docker run -p 8000:8000 --env-file backend/.env tripmate-ai

```



\## AWS Deployment



The application was containerized using Docker and deployed using:



\- Amazon ECR for storing the Docker image.

\- Amazon ECS with AWS Fargate for running the container.

\- AWS Secrets Manager for securely managing the Groq API key.



\## Project Repository



GitHub: https://github.com/deekshitha2206-hue/TripMate-AI



\## Author



Developed as part of the AI Engineer Workshop – Week 7 Project.



\*\*Project Name:\*\* TripMate AI – Multi-Agent Travel Planning Assistant

