// src/api/auth.js
import api from "./client";

// 🔹 Înregistrare utilizator
export async function register(payload) {
  const { data } = await api.post("/auth/register", payload);
  return data;
}

// 🔹 Login utilizator
export async function login(email, password) {
  const { data } = await api.post("/auth/login", { email, password });
  // Salvează tokenul JWT
  localStorage.setItem("access_token", data.access_token);
  localStorage.setItem("role", data.role);
  return data;
}

// 🔹 Logout
export function logout() {
  localStorage.removeItem("access_token");
  localStorage.removeItem("role");
}
