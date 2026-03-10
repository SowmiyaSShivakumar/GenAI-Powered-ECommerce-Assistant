# GenAI-Powered E-Commerce Assistant (Phase: GenAI Product Search)

This implementation covers only **GenAI Product Search** from the problem statement:
- Natural language query input
- Semantic retrieval using OpenAI embeddings + ChromaDB
- Result limit control (1 to 15)
- Product results with breadcrumb and required display fields

It does **not** include chatbot, recommendation agent, or full multi-agent orchestration yet.

## Project Structure

```text
GenAI-Powered-ECommerce-Assistant/
  walmart-products.xlsx
  backend/
    app/
      config.py
      main.py
      schemas.py
      services/
        data_loader.py
        ingestion_service.py
        openai_service.py
        search_service.py
        vector_store.py
    scripts/
      reindex_products.py
    requirements.txt
    .env.example
  frontend/
    src/
      api/searchApi.js
      components/SearchForm.jsx
      components/ProductCard.jsx
      App.jsx
    package.json
    tailwind.config.js
    postcss.config.js
    vite.config.js
    .env.example
```

## Dataset Columns Used

The backend validates and uses these exact columns from `walmart-products.xlsx`:

`final_price`, `currency`, `specifications`, `image_urls`, `available_for_delivery`, `available_for_pickup`, `brand`, `review_count`, `description`, `product_id`, `product_name`, `category_name`, `root_category_name`, `main_image`, `rating`, `unit_price`, `colors`, `seller`, `other_attributes`, `customer_reviews`, `ingredients`

## Backend Setup (FastAPI + OpenAI + ChromaDB)

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Set in `backend/.env`:
- `OPENAI_API_KEY`
- (optional) model and path values

Run backend:

```bash
uvicorn app.main:app --reload --port 8000
```

API endpoint:
- `POST /api/v1/search/products`
  - body: `{"query":"Show me affordable protein powders with good ratings","limit":10}`

## Frontend Setup (React + Tailwind)

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

Frontend default URL: `http://localhost:5173`

## Notes

- On first backend startup, products are ingested into ChromaDB automatically.
- Re-index manually after dataset changes:

```bash
cd backend
python scripts/reindex_products.py
```
