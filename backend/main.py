from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner_agent import run_planner
from agents.code_agent import generate_scripts
from agents.prefab_agent import generate_prefabs

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
def generate_game(req: PromptRequest):

    plan = run_planner(req.prompt)

    scripts = generate_scripts(plan)

    prefabs = generate_prefabs(plan)

    return {
        "status": "success",
        "plan": plan,
        "scripts": scripts,
        "prefabs": prefabs
    }
