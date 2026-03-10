import { useState } from "react";
import ProductCard from "./components/ProductCard";
import SearchForm from "./components/SearchForm";
import { searchProducts } from "./api/searchApi";

const DEFAULT_QUERY = "Show me affordable organic skincare products with good reviews";

export default function App() {
  const [query, setQuery] = useState(DEFAULT_QUERY);
  const [limit, setLimit] = useState(10);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [results, setResults] = useState([]);
  const [intent, setIntent] = useState(null);

  async function handleSearch(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    try {
      const data = await searchProducts(query, limit);
      setResults(data.results || []);
      setIntent(data.parsed_intent || null);
    } catch (err) {
      const message = err?.response?.data?.detail || "Search request failed";
      setError(message);
      setResults([]);
      setIntent(null);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-50 px-4 py-8">
      <div className="mx-auto max-w-6xl space-y-5">
        <header>
          <h1 className="text-2xl font-bold text-slate-900">GenAI Product Search</h1>
          <p className="text-sm text-slate-600">
            FastAPI + OpenAI + ChromaDB semantic retrieval using the provided e-commerce dataset.
          </p>
        </header>

        <SearchForm
          query={query}
          onQueryChange={setQuery}
          limit={limit}
          onLimitChange={setLimit}
          onSubmit={handleSearch}
          loading={loading}
        />

        {intent && (
          <section className="rounded-xl border border-blue-100 bg-blue-50 p-4 text-sm text-blue-900">
            <p className="font-semibold">Interpreted query intent</p>
            <p>Category hint: {intent.category_hint || "None"}</p>
            <p>Max price: {intent.max_price ?? "None"}</p>
            <p>Min rating: {intent.min_rating ?? "None"}</p>
            <p>Attributes: {(intent.attribute_hints || []).join(", ") || "None"}</p>
          </section>
        )}

        {error && <p className="rounded-lg bg-red-100 p-3 text-sm text-red-700">{error}</p>}

        <section className="space-y-3">
          {results.map((product) => (
            <ProductCard key={`${product.product_id}-${product.score}`} product={product} />
          ))}
          {!loading && !error && results.length === 0 && (
            <p className="rounded-lg bg-white p-4 text-sm text-slate-500">
              No products to show. Run a search query.
            </p>
          )}
        </section>
      </div>
    </main>
  );
}
