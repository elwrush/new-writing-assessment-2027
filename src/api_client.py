"""OpenRouter API client for Qwen2.5-VL-32B vision model."""

import re
import json
import logging
from typing import Dict, Any

import requests

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "qwen/qwen2.5-vl-32b-instruct"

PROMPT = """You are processing a handwritten student response sheet.

The page has a clearly labelled header block at the top containing a student ID
field (e.g. "ID: 12345").

Extract:
1. The student ID from the header block
2. All handwritten text on the page

Respond ONLY with this JSON object — no other text:
{
"student_id": "<extracted ID or null if illegible>",
"id_confidence": "<high|medium|low>",
"student_text": "<full transcription of handwritten content>"
}

If the ID is missing or illegible, set student_id to null and id_confidence to "low".
"""

log = logging.getLogger(__name__)


class OpenRouterClient:
    """Client for interacting with OpenRouter API for vision tasks."""
    
    def __init__(self, api_key: str, model: str = MODEL, timeout: int = 60):
        """Initialize the client.
        
        Args:
            api_key: OpenRouter API key.
            model: Model identifier to use.
            timeout: Request timeout in seconds.
        """
        self.api_key = api_key
        self.model = model
        self.timeout = timeout
    
    def call_vision_model(self, image_b64: str) -> Dict[str, Any]:
        """Call the vision model with a base64-encoded image.
        
        Args:
            image_b64: Base64-encoded image string.
            
        Returns:
            Parsed JSON response from the model.
            
        Raises:
            requests.HTTPError: If the API call fails.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "max_tokens": 2000,
            "temperature": 0.1,
            "messages": [{
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}
                    },
                    {"type": "text", "text": PROMPT}
                ]
            }]
        }
        
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=self.timeout
        )
        response.raise_for_status()
        
        content = response.json()["choices"][0]["message"]["content"]
        content = re.sub(r"```json|```", "", content).strip()
        return json.loads(content)


def call_qwen(image_b64: str, api_key: str) -> Dict[str, Any]:
    """Convenience function to call Qwen vision model.
    
    Args:
        image_b64: Base64-encoded image string.
        api_key: OpenRouter API key.
        
    Returns:
        Parsed JSON response from the model.
    """
    client = OpenRouterClient(api_key)
    return client.call_vision_model(image_b64)