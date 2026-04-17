// src/api/account.js
import api from "./client";

export async function fetchProfile() {
  const { data } = await api.get("/account/me");
  return data; // { id, email, name, role, created_at }
}

export async function changePassword(oldPassword, newPassword) {
  const { data } = await api.post("/account/password", {
    old_password: oldPassword,
    new_password: newPassword,
  });
  return data;
}

export async function fetchOverview() {
  const { data } = await api.get("/account/overview");
  return data; // { subscription, usage }
}
