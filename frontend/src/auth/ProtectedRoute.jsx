// src/auth/ProtectedRoute.jsx
import { Navigate } from "react-router-dom";
import { useAuth } from "@/auth/AuthContext";

const PLAN_LIMITS = {
  FREE: 10,
  STANDARD: 100,
  PREMIUM: 1000,
};

export default function ProtectedRoute({ children, requireAdmin = false, requirePlan = false }) {
  const { user, plan, usage, loading } = useAuth();

  if (loading) {
    return <div className="p-6 text-slate-300">Se încarcă...</div>;
  }

  // 🚫 Neautentificat
  if (!user) return <Navigate to="/login" replace />;

  // 👑 Doar admini
  if (requireAdmin && user.role !== "admin") {
    return <Navigate to="/chat" replace />;
  }

  // 🔒 Doar pentru useri cu abonament activ
  if (requirePlan) {
    if (!plan || plan.status !== "active") {
      return <Navigate to="/plans" replace />;
    }

    const limit = PLAN_LIMITS[plan.plan?.toUpperCase()] ?? null;
    if (limit && usage?.messages_used >= limit) {
      return <Navigate to="/plans" replace />;
    }
  }

  return children;
}
