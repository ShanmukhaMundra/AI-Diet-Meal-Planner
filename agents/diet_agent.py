import json
from services.llm_client import LLMClient
from models import DietInput, DietResponse

class DietAgent:
    def __init__(self):
        self.llm = LLMClient()

    def run(self, data: DietInput) -> DietResponse:
        prompt = (
            "You are a nutrition assistant. Given these cleaned ingredients:\n"
            f"{data.items}\n"
            f"And the user's dietary preference: {data.diet}\n"
            "Return a JSON object with:\n"
            '  "compatible_items": a filtered list of ingredients that fit the diet,\n'
            '  "suggested_recipe_ideas": exactly five diet-friendly meal ideas.\n'
            "Respond ONLY with valid JSON."
        )

        response_str = self.llm.call_model_json(prompt)
        response_json = json.loads(response_str)

        return DietResponse(**response_json)
