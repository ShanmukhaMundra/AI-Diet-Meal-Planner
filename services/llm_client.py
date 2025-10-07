import os, json
from typing import Dict, Any
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
# Support both GROQ_API_KEY and GROQ_API for flexibility
_groq_key =  os.getenv("GROQ_API")


class LLMClient:
    def __init__(self):
        self.api_key = _groq_key
        if not self.api_key:
            raise RuntimeError("Groq API key not set. Please set GROQ_API_KEY (or GROQ_API) in your environment.")
        # Point the OpenAI SDK at Groq's OpenAI-compatible base URL
        self.client = OpenAI(api_key=self.api_key, base_url="https://api.groq.com/openai/v1/chat/completions")
        self.model = 'llama3-8b-8192'

    def call_model_json(self, prompt: str) -> Dict[str, Any]:
        """
        Call Groq Llama 3 with instructions to return a strict JSON object.
        Returns a Python dict parsed from the model's JSON response. On failure,
        returns a dict with an 'error' field and the raw response content.
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that responds ONLY with a valid JSON object."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        try:
            return json.loads(content)
        except Exception:
            return {"error": "Model did not return valid JSON", "raw_response": content}