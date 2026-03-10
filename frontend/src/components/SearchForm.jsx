export default function SearchForm({
  query,
  onQueryChange,
  limit,
  onLimitChange,
  onSubmit,
  loading
}) {
  return (
    <form onSubmit={onSubmit} className="rounded-xl bg-white p-5 shadow-sm">
      <div className="grid gap-4 md:grid-cols-5">
        <div className="md:col-span-4">
          <label className="mb-1 block text-sm font-medium text-slate-700">
            Natural language search
          </label>
          <input
            type="text"
            value={query}
            onChange={(e) => onQueryChange(e.target.value)}
            placeholder="Show me affordable organic skincare products with good reviews"
            className="w-full rounded-lg border border-slate-300 px-3 py-2 outline-none focus:border-blue-500"
          />
        </div>
        <div>
          <label className="mb-1 block text-sm font-medium text-slate-700">Result limit</label>
          <select
            value={limit}
            onChange={(e) => onLimitChange(Number(e.target.value))}
            className="w-full rounded-lg border border-slate-300 px-3 py-2 outline-none focus:border-blue-500"
          >
            {Array.from({ length: 15 }, (_, index) => index + 1).map((value) => (
              <option key={value} value={value}>
                {value}
              </option>
            ))}
          </select>
        </div>
      </div>
      <button
        type="submit"
        disabled={loading}
        className="mt-4 rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-slate-400"
      >
        {loading ? "Searching..." : "Search Products"}
      </button>
    </form>
  );
}
