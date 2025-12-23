from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from utils import get_response_from_ai_agent

app = FastAPI(title="AI-AGENT")

all_available_models = ["llama-3.3-70b-versatile", "gpt-4o-mini"]

class Request(BaseModel):
    model_name: str
    system_prompt: str
    messages: List[str]


@app.post("/chat")
def chat_endpoint(request: Request):
    if request.model_name not in all_available_models:
        return {"error": f"Invalid model_name. Choose from {all_available_models}"}

    query = request.messages[-1] if request.messages else ""
    response = get_response_from_ai_agent(
        model_name=request.model_name,
        query=query,
        system_prompt=request.system_prompt,
    )
    return {"response": response}