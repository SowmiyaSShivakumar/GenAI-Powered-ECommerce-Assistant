from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")

    openai_api_key: str = Field(default="")
    openai_embedding_model: str = Field(default="text-embedding-3-small")
    openai_chat_model: str = Field(default="gpt-4.1-mini")
    chroma_collection_name: str = Field(default="ecommerce_products")
    chroma_persist_directory: str = Field(default="./chroma_db")
    chroma_anonymized_telemetry: bool = Field(default=False)
    dataset_path: str = Field(default="../walmart-products.xlsx")
    api_cors_origins: str = Field(default="http://localhost:5173")

    @property
    def dataset_abs_path(self) -> Path:
        return (BASE_DIR / self.dataset_path).resolve()

    @property
    def chroma_abs_dir(self) -> Path:
        return (BASE_DIR / self.chroma_persist_directory).resolve()

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.api_cors_origins.split(",") if origin.strip()]


settings = Settings()
