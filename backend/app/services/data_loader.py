from pathlib import Path

import pandas as pd

from app.schemas import DatasetRow


EXPECTED_COLUMNS = [
    "final_price",
    "currency",
    "specifications",
    "image_urls",
    "available_for_delivery",
    "available_for_pickup",
    "brand",
    "review_count",
    "description",
    "product_id",
    "product_name",
    "category_name",
    "root_category_name",
    "main_image",
    "rating",
    "unit_price",
    "colors",
    "seller",
    "other_attributes",
    "customer_reviews",
    "ingredients",
]


def load_dataset_rows(dataset_path: Path) -> list[DatasetRow]:
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    df = pd.read_excel(dataset_path)
    missing = [column for column in EXPECTED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset missing expected columns: {missing}")

    df = df[EXPECTED_COLUMNS].copy()
    return df.to_dict(orient="records")
