function boolLabel(value) {
  if (value === true) return "Yes";
  if (value === false) return "No";
  return "Unknown";
}

export default function ProductCard({ product }) {
  return (
    <article className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
      <p className="mb-2 text-xs text-slate-500">{product.breadcrumb}</p>
      <div className="grid gap-4 md:grid-cols-5">
        <div className="md:col-span-1">
          {product.main_image ? (
            <img
              src={product.main_image}
              alt={product.product_name}
              className="h-28 w-full rounded-lg object-cover"
            />
          ) : (
            <div className="flex h-28 items-center justify-center rounded-lg bg-slate-100 text-sm text-slate-500">
              No image
            </div>
          )}
        </div>
        <div className="md:col-span-4">
          <h2 className="text-lg font-semibold text-slate-900">{product.product_name}</h2>
          <p className="mt-1 text-sm text-slate-600">{product.description || "No description"}</p>
          <div className="mt-3 grid gap-2 text-sm text-slate-700 md:grid-cols-3">
            <p><span className="font-medium">Product ID:</span> {product.product_id}</p>
            <p>
              <span className="font-medium">Price:</span>{" "}
              {product.final_price ?? "N/A"} {product.currency || ""}
            </p>
            <p><span className="font-medium">Rating:</span> {product.rating ?? "N/A"}</p>
            <p><span className="font-medium">Brand:</span> {product.brand || "N/A"}</p>
            <p>
              <span className="font-medium">Delivery:</span>{" "}
              {boolLabel(product.available_for_delivery)}
            </p>
            <p>
              <span className="font-medium">Pickup:</span>{" "}
              {boolLabel(product.available_for_pickup)}
            </p>
          </div>
          <details className="mt-3 rounded-md bg-slate-50 p-2 text-sm">
            <summary className="cursor-pointer font-medium">Additional metadata</summary>
            <div className="mt-2 space-y-1 text-slate-700">
              <p><span className="font-medium">Colors:</span> {product.colors || "N/A"}</p>
              <p><span className="font-medium">Ingredients:</span> {product.ingredients || "N/A"}</p>
              <p><span className="font-medium">Specifications:</span> {product.specifications || "N/A"}</p>
            </div>
          </details>
        </div>
      </div>
    </article>
  );
}
