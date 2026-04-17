import api from "./client";

/**
 * Creează un abonament nou pentru utilizatorul curent.
 * @param {"FREE"|"STANDARD"|"PREMIUM"} planCode
 */
export async function createSubscription(planCode) {
  const { data } = await api.post(`/subscriptions/create?plan=${planCode}`);
  return data;
}

/**
 * Verifică dacă utilizatorul mai are încercări disponibile.
 */
export async function checkRemaining() {
  const { data } = await api.get("/subscriptions/check");
  return data;
}

/**
 * Consumă o încercare din abonamentul curent.
 */
export async function consumeAttempt() {
  const { data } = await api.post("/subscriptions/consume");
  return data;
}
