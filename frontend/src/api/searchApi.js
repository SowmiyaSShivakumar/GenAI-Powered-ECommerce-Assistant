import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8010";

const api = axios.create({
  baseURL: API_BASE_URL
});

export async function searchProducts(query, limit) {
  const response = await api.post("/api/v1/search/products", { query, limit });
  return response.data;
}
