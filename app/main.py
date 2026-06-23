from fastapi import FastAPI
from pydantic import BaseModel

from app.graph.workflow import build_workflow

app = FastAPI()

workflow = build_workflow()

class QueryRequest(BaseModel):
    query: str

@app.post("/ask")
def ask_agent(request: QueryRequest):

    initial_state = {
        "user_query": request.query,
        "policy_context": "",
        "reasoning_output": {},
        "final_response": {}
    }

    result = workflow.invoke(initial_state)

    return result["final_response"]