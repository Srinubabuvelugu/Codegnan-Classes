import { useEffect, useState } from "react";
import api, { errMsg, productImage, rupees } from "../api/axios";

export default function Products() {
  const [products, setProducts] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/products")
      .then((res) => setProducts(res.data.data))
      .catch((err) => setError(errMsg(err)))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p className="p-10 text-muted">Loading products…</p>;
  if (error) return <p className="p-10 text-danger">{error}</p>;
  if (!products.length)
    return <p className="p-10 text-muted">No products yet. Add one from the admin panel.</p>;

  return (
    <div className="mx-auto max-w-6xl px-4 py-10">
      <h1 className="font-display text-3xl font-bold tracking-tight mb-6">Products</h1>
      <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
        {products.map((p) => (
          <article key={p.productid} className="overflow-hidden rounded-xl border border-line bg-white">
            <div className="aspect-square bg-paper">
              {p.filename && (
                <img src={productImage(p.filename)} alt={p.productname}
                     className="h-full w-full object-cover" />
              )}
            </div>
            <div className="p-4">
              <h2 className="font-medium leading-snug">{p.productname}</h2>
              <p className="text-sm text-muted">{p.category}</p>
              <p className="mt-2 font-display text-lg font-bold">{rupees(p.price)}</p>
              {p.stock === 0 && <p className="mt-1 text-sm text-danger">Out of stock</p>}
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
