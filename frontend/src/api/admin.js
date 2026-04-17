import api from "./client";

// ---- USERS ----
export async function getUsers() {
  const { data } = await api.get("/admin/users");
  return data;
}

export async function updateUser(id, payload) {
  const { data } = await api.put(`/admin/users/${id}`, payload);
  return data;
}

export async function deleteUser(id) {
  await api.delete(`/admin/users/${id}`);
}

// ---- PLANS ----
export async function getPlans() {
  const { data } = await api.get("/admin/plans");
  return data;
}

export async function createPlan(payload) {
  const { data } = await api.post("/admin/plans", payload);
  return data;
}

export async function updatePlan(id, payload) {
  const { data } = await api.put(`/admin/plans/${id}`, payload);
  return data;
}

export async function deactivatePlan(id) {
  const { data } = await api.delete(`/admin/plans/${id}`);
  return data;
}
