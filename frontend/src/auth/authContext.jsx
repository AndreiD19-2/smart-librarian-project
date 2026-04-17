// src/auth/AuthContext.jsx
import { createContext, useContext, useEffect, useState } from "react";
import { login as apiLogin, logout as apiLogout } from "@/api/auth";
import { fetchProfile, fetchOverview } from "@/api/account";

const AuthCtx = createContext({
  user: null,
  loading: true,
  plan: null,
  usage: null,
  login: async () => {},
  logout: () => {},
  refresh: async () => {},
  refreshOverview: async () => {},
});

export function useAuth() {
  return useContext(AuthCtx);
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [plan, setPlan] = useState(null);
  const [usage, setUsage] = useState(null);

  // 🔁 Reîncarcă datele utilizatorului curent
  async function refresh() {
    try {
      const u = await fetchProfile();
      setUser(u);
      await refreshOverview();
    } catch (err) {
      console.warn("[AuthContext] Not authenticated:", err);
      setUser(null);
      setPlan(null);
      setUsage(null);
    } finally {
      setLoading(false);
    }
  }

  // 🔄 Reîncarcă doar informațiile despre plan și usage
  async function refreshOverview() {
    try {
      const data = await fetchOverview();
      setPlan(data.subscription || null);
      setUsage(data.usage || null);
    } catch {
      setPlan(null);
      setUsage(null);
    }
  }

  // 🔐 Login + salvare token și rol
  async function login(email, password) {
    const res = await apiLogin(email, password);
    const { access_token, role } = res;

    // Salvează token-ul și rolul
    localStorage.setItem("access_token", access_token);
    localStorage.setItem("role", role);

    await refresh();
    return role;
  }

  // 🚪 Logout complet
  function logout() {
    apiLogout();
    localStorage.removeItem("access_token");
    localStorage.removeItem("role");
    setUser(null);
    setPlan(null);
    setUsage(null);
  }

  // 🧩 La montare -> verificăm sesiunea curentă
  useEffect(() => {
    refresh();
  }, []);

  return (
    <AuthCtx.Provider
      value={{
        user,
        loading,
        plan,
        usage,
        login,
        logout,
        refresh,
        refreshOverview,
      }}
    >
      {children}
    </AuthCtx.Provider>
  );
}
