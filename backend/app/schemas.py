from typing import Any

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    limit: int = Field(default=10, ge=1, le=15)


class ParsedIntent(BaseModel):
    category_hint: str | None = None
    max_price: float | None = None
    min_rating: float | None = None
    attribute_hints: list[str] = Field(default_factory=list)


class ProductResult(BaseModel):
    product_id: str
    product_name: str
    description: str | None = None
    main_image: str | None = None
    final_price: float | None = None
    currency: str | None = None
    rating: float | None = None
    brand: str | None = None
    available_for_delivery: bool | None = None
    available_for_pickup: bool | None = None
    category_name: str | None = None
    root_category_name: str | None = None
    colors: str | None = None
    ingredients: str | None = None
    specifications: str | None = None
    unit_price: str | None = None
    review_count: int | None = None
    image_urls: str | None = None
    seller: str | None = None
    other_attributes: str | None = None
    customer_reviews: str | None = None
    score: float
    breadcrumb: str


class SearchResponse(BaseModel):
    parsed_intent: ParsedIntent
    total_results: int
    results: list[ProductResult]


DatasetRow = dict[str, Any]
