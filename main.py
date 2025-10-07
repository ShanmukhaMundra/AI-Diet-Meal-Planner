from fastapi import FastAPI
from fastapi.responses import Response
from models import (
    InventoryInput, DietInput,
    InventoryResponse, DietResponse
)
from agents.diet_agent import DietAgent
from agents.inventory_agent import InventoryAgent


app = FastAPI(title="AI Diet & Meal Planner")

@app.get("/")
async def root():
    return {"message": "Success!"}


@app.post("/inventory", response_model=InventoryResponse)
def process_inventory(data: InventoryInput):
    """Clean and validate ingredient list."""
    agent = InventoryAgent()
    return agent.run(data)

@app.post("/diet", response_model=DietResponse)
def process_diet(data: DietInput):
    """Apply dietary rules and suggest recipes."""
    agent = DietAgent()
    return agent.run(data)