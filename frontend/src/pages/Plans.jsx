import { useEffect, useState } from "react";
import { createSubscription } from "@/api/subscription";

export default function PlansPage() {
  const [plans] = useState([
    { id: 1, code: "FREE", name: "Free", price_cents: 0, currency: "EUR", desc: "10 încercări/lună" },
    { id: 2, code: "STANDARD", name: "Standard", price_cents: 499, currency: "EUR", desc: "100 încercări/lună" },
    { id: 3, code: "PREMIUM", name: "Premium", price_cents: 1499, currency: "EUR", desc: "Nelimitat" },
  ]);
  const [message, setMessage] = useState("");

  async function handleActivate(planCode) {
    try {
      const res = await createSubscription(planCode);
      setMessage(`✅ ${res.message}`);
    } catch (e) {
      setMessage(e.response?.data?.detail || "Eroare la activarea abonamentului.");
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 text-gray-100 p-6">
      <h1 className="text-3xl font-bold mb-6">Planuri disponibile</h1>
      <div className="grid md:grid-cols-3 gap-6">
        {plans.map((p) => (
          <div key={p.id} className="border border-slate-700 p-6 rounded-2xl bg-slate-900/70 shadow-lg">
            <h2 className="text-2xl font-semibold mb-2 text-blue-400">{p.name}</h2>
            <p className="text-sm text-gray-400 mb-3">{p.desc}</p>
            <p className="text-lg mb-4 font-bold text-gray-100">
              {p.price_cents / 100} {p.currency} / lună
            </p>
            <button
              className="bg-blue-600 hover:bg-blue-700 text-white px-5 py-2 rounded-lg"
              onClick={() => handleActivate(p.code)}
            >
              Activează planul
            </button>
          </div>
        ))}
      </div>
      {message && (
        <div className="mt-6 bg-slate-800 border border-slate-700 rounded-lg p-4 text-center text-sm">
          {message}
        </div>
      )}
    </div>
  );
}
