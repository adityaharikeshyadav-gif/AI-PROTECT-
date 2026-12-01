import json
import os
from typing import Any, Dict, Optional

from google import genai
from google.genai import types

try:
    import tiktoken
    _ENCODER = tiktoken.get_encoding("cl100k_base")
except Exception:
    _ENCODER = None


def count_tokens(text: str) -> int:
    """Count tokens deterministically using tiktoken or a word/char fallback."""
    if not text:
        return 0
    if _ENCODER is not None:
        return len(_ENCODER.encode(text))
    return max(1, len(text) // 4)


class GeminiService:
    """Wrapper around the official google-genai SDK."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-2.5-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY is not set. Provide it in .env or pass api_key in the request."
            )
        self.model = model
        self.client = genai.Client(api_key=self.api_key)

    def generate_json(self, system_instruction: str, user_content: str) -> Dict[str, Any]:
        """Call Gemini and return parsed JSON."""
        response = self.client.models.generate_content(
            model=self.model,
            contents=user_content,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                temperature=0.1,
            ),
        )
        raw_text = (response.text or "").strip()
        if not raw_text:
            raise ValueError("Empty response from Gemini")
        return json.loads(raw_text)
