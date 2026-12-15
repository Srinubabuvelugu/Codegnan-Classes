import { useEffect, useState } from "react";
import api, { errMsg, rupees } from "../../api/axios";

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/admin/dashboard")
      .then((res) => setStats(res.data.data))
      .catch((err) => setError(errMsg(err)));
  }, []);

  if (error) return <p className="p-10 text-danger">{error}</p>;
  if (!stats) return <p className="p-10 text-muted">Loading…</p>;

  const items = [
    ["Products", stats.total_products],
    ["Customers", stats.total_users],
    ["Orders", stats.total_orders],
    ["Revenue", rupees(stats.total_amount)],
  ];

  return (
    <div className="mx-auto max-w-6xl px-4 py-10">
      <h1 className="font-display text-3xl font-bold tracking-tight mb-6">Dashboard</h1>
      <dl className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {items.map(([label, value]) => (
          <div key={label} className="rounded-xl border border-line bg-white p-5">
            <dt className="text-sm text-muted">{label}</dt>
            <dd className="mt-1 font-display text-3xl font-bold">{value}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}
