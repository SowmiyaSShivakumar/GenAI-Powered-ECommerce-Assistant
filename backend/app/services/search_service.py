from app.schemas import ParsedIntent, ProductResult, SearchResponse
from app.services.helpers import (
    extract_first_url_from_json_list,
    normalize_url,
    safe_bool,
    safe_float,
    safe_int,
    safe_str,
)
from app.services.openai_service import OpenAIService
from app.services.vector_store import VectorStore


def _matches_filters(price: float | None, rating: float | None, intent: ParsedIntent) -> bool:
    if intent.max_price is not None and price is not None and price > intent.max_price:
        return False
    if intent.min_rating is not None and rating is not None and rating < intent.min_rating:
        return False
    return True


def _extra_score(metadata: dict, row: dict, intent: ParsedIntent) -> float:
    text = " ".join(
        [
            safe_str(metadata.get("category_name") or row.get("category_name")).lower(),
            safe_str(metadata.get("root_category_name") or row.get("root_category_name")).lower(),
            safe_str(row.get("description")).lower(),
            safe_str(row.get("product_name")).lower(),
            safe_str(row.get("specifications")).lower(),
            safe_str(row.get("ingredients")).lower(),
        ]
    )

    boost = 0.0
    if intent.category_hint and intent.category_hint.lower() in text:
        boost += 0.08
    for hint in intent.attribute_hints:
        if hint.lower() in text:
            boost += 0.02
    return boost


def _to_product_result(row: dict, score: float) -> ProductResult:
    root = safe_str(row.get("root_category_name")) or "Unknown"
    category = safe_str(row.get("category_name")) or "Unknown"
    name = safe_str(row.get("product_name")) or "Unknown Product"
    breadcrumb = f"Home > {root} > {category} > {name}"

    main_image = normalize_url(row.get("main_image")) or extract_first_url_from_json_list(
        row.get("image_urls")
    )

    return ProductResult(
        product_id=safe_str(row.get("product_id")),
        product_name=name,
        description=safe_str(row.get("description")) or None,
        main_image=main_image,
        final_price=safe_float(row.get("final_price")),
        currency=safe_str(row.get("currency")) or None,
        rating=safe_float(row.get("rating")),
        brand=safe_str(row.get("brand")) or None,
        available_for_delivery=safe_bool(row.get("available_for_delivery")),
        available_for_pickup=safe_bool(row.get("available_for_pickup")),
        category_name=safe_str(row.get("category_name")) or None,
        root_category_name=safe_str(row.get("root_category_name")) or None,
        colors=safe_str(row.get("colors")) or None,
        ingredients=safe_str(row.get("ingredients")) or None,
        specifications=safe_str(row.get("specifications")) or None,
        unit_price=safe_str(row.get("unit_price")) or None,
        review_count=safe_int(row.get("review_count")),
        image_urls=safe_str(row.get("image_urls")) or None,
        seller=safe_str(row.get("seller")) or None,
        other_attributes=safe_str(row.get("other_attributes")) or None,
        customer_reviews=safe_str(row.get("customer_reviews")) or None,
        score=round(score, 4),
        breadcrumb=breadcrumb,
    )


def search_products(
    query: str,
    limit: int,
    rows_by_id: dict[str, dict],
    vector_store: VectorStore,
    openai_service: OpenAIService,
) -> SearchResponse:
    parsed_intent = openai_service.parse_search_query(query)
    query_embedding = openai_service.embed_texts([query])[0]
    if vector_store.count() == 0:
        return SearchResponse(parsed_intent=parsed_intent, total_results=0, results=[])

    raw = vector_store.query(embedding=query_embedding, n_results=max(limit * 4, 20))

    ids = raw.get("ids", [[]])[0]
    metadatas = raw.get("metadatas", [[]])[0]
    distances = raw.get("distances", [[]])[0]

    ranked_results: list[ProductResult] = []
    for product_id, metadata, distance in zip(ids, metadatas, distances):
        if not metadata:
            continue
        row = rows_by_id.get(safe_str(product_id))
        if not row:
            continue
        row_price = safe_float(row.get("final_price"))
        row_rating = safe_float(row.get("rating"))
        if not _matches_filters(row_price, row_rating, parsed_intent):
            continue

        semantic_score = max(0.0, 1.0 - float(distance))
        final_score = semantic_score + _extra_score(metadata, row, parsed_intent)
        ranked_results.append(_to_product_result(row=row, score=final_score))

    ranked_results.sort(key=lambda item: item.score, reverse=True)
    limited = ranked_results[:limit]

    return SearchResponse(
        parsed_intent=parsed_intent,
        total_results=len(limited),
        results=limited,
    )
