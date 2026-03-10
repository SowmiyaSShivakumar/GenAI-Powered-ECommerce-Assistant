from openai import OpenAI

from app.config import settings
from app.schemas import ParsedIntent
from app.services.helpers import safe_json_loads


class OpenAIService:
    def __init__(self) -> None:
        if not settings.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required")
        self.client = OpenAI(api_key=settings.openai_api_key)

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        response = self.client.embeddings.create(
            model=settings.openai_embedding_model,
            input=texts,
        )
        return [item.embedding for item in response.data]

    def parse_search_query(self, user_query: str) -> ParsedIntent:
        prompt = (
            "Extract user shopping constraints from the query. "
            "Return strict JSON only with keys: "
            "category_hint (string or null), max_price (number or null), "
            "min_rating (number or null), attribute_hints (array of strings)."
        )
        response = self.client.chat.completions.create(
            model=settings.openai_chat_model,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_query},
            ],
            temperature=0,
            response_format={"type": "json_object"},
        )
        raw_text = response.choices[0].message.content or "{}"
        parsed = safe_json_loads(raw_text)
        return ParsedIntent(
            category_hint=parsed.get("category_hint"),
            max_price=parsed.get("max_price"),
            min_rating=parsed.get("min_rating"),
            attribute_hints=parsed.get("attribute_hints", []),
        )
