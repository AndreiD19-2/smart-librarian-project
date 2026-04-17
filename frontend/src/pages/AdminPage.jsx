import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getUsers, deleteUser, updateUser } from "@/api/admin";
import Sidebar from "@/components/Sidebar";
import Navbar from "@/components/Navbar";

export default function AdminPage() {
  const [users, setUsers] = useState([]);
  const [editing, setEditing] = useState(null);
  const [form, setForm] = useState({ name: "", role: "", password: "" });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  async function refreshUsers() {
    try {
      const data = await getUsers();
      setUsers(data);
    } catch (err) {
      setError("Eroare la încărcarea utilizatorilor.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    const token = localStorage.getItem("token");
    const role = localStorage.getItem("role");

    if (!token) navigate("/login");
    if (role !== "admin") navigate("/chat");

    refreshUsers();
  }, [navigate]);

  async function handleDelete(id) {
    if (confirm("Ești sigur că vrei să ștergi acest utilizator?")) {
      await deleteUser(id);
      refreshUsers();
    }
  }

  function handleEdit(u) {
    setEditing(u);
    setForm({ name: u.name || "", role: u.role, password: "" });
  }

  async function handleSave() {
    await updateUser(editing.id, form);
    setEditing(null);
    refreshUsers();
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen bg-slate-950 text-gray-400">
        Se încarcă utilizatorii...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-800 text-gray-100">
      <Sidebar />
      <div className="ml-60">
        <Navbar />

        <main className="p-8">
          <div className="flex items-center justify-between mb-8">
            <h1 className="text-4xl font-extrabold text-indigo-400">
              👑 Panou de administrare
            </h1>
            <button
              className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-lg font-semibold transition"
              onClick={() => alert("Funcția de creare user urmează")}
            >
              ➕ Creează utilizator nou
            </button>
          </div>

          {error && (
            <div className="text-center mb-6 text-red-500 font-semibold">
              {error}
            </div>
          )}

          <div className="bg-slate-900/70 border border-slate-800 rounded-2xl shadow-xl overflow-hidden">
            <table className="w-full border-collapse">
              <thead className="bg-slate-800/80 text-slate-200 uppercase text-sm">
                <tr>
                  <th className="p-4 text-left">Email</th>
                  <th className="p-4 text-left">Nume</th>
                  <th className="p-4 text-left">Rol</th>
                  <th className="p-4 text-left">Creat</th>
                  <th className="p-4 text-right">Acțiuni</th>
                </tr>
              </thead>
              <tbody>
                {users.map((u, idx) => (
                  <tr
                    key={u.id}
                    className={`${
                      idx % 2 === 0 ? "bg-slate-900/30" : "bg-slate-900/10"
                    } hover:bg-slate-800/40 transition`}
                  >
                    <td className="p-4">{u.email}</td>
                    <td className="p-4">{u.name || "—"}</td>
                    <td
                      className={`p-4 font-semibold ${
                        u.role === "admin"
                          ? "text-red-400"
                          : "text-cyan-400"
                      }`}
                    >
                      {u.role}
                    </td>
                    <td className="p-4">
                      {new Date(u.created_at).toLocaleString("ro-RO")}
                    </td>
                    <td className="p-4 text-right space-x-2">
                      <button
                        onClick={() => handleEdit(u)}
                        className="bg-blue-600 hover:bg-blue-700 px-3 py-1 rounded-md text-sm"
                      >
                        ✏️ Editează
                      </button>
                      <button
                        onClick={() => handleDelete(u.id)}
                        className="bg-red-600 hover:bg-red-700 px-3 py-1 rounded-md text-sm"
                      >
                        🗑️ Șterge
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </main>
      </div>

      {/* 🔧 MODAL EDITARE */}
      {editing && (
        <div className="fixed inset-0 bg-black/70 flex items-center justify-center z-50">
          <div className="bg-slate-900 border border-slate-700 rounded-2xl p-8 w-[420px] shadow-2xl">
            <h2 className="text-2xl font-bold mb-6 text-indigo-400 text-center">
              ✏️ Editează utilizator
            </h2>

            <label className="block mb-2 text-sm text-gray-300">Nume</label>
            <input
              type="text"
              value={form.name}
              onChange={(e) => setForm({ ...form, name: e.target.value })}
              className="w-full p-2 mb-4 bg-slate-800 border border-slate-700 rounded-md text-gray-100 focus:ring-2 focus:ring-indigo-500 outline-none"
            />

            <label className="block mb-2 text-sm text-gray-300">Rol</label>
            <select
              value={form.role}
              onChange={(e) => setForm({ ...form, role: e.target.value })}
              className="w-full p-2 mb-4 bg-slate-800 border border-slate-700 rounded-md text-gray-100 focus:ring-2 focus:ring-indigo-500 outline-none"
            >
              <option value="user">user</option>
              <option value="admin">admin</option>
            </select>

            <label className="block mb-2 text-sm text-gray-300">
              Parolă nouă (opțional)
            </label>
            <input
              type="password"
              value={form.password}
              onChange={(e) =>
                setForm({ ...form, password: e.target.value })
              }
              className="w-full p-2 mb-6 bg-slate-800 border border-slate-700 rounded-md text-gray-100 focus:ring-2 focus:ring-indigo-500 outline-none"
            />

            <div className="flex justify-end space-x-3">
              <button
                onClick={() => setEditing(null)}
                className="bg-slate-700 hover:bg-slate-600 px-4 py-2 rounded-md"
              >
                Anulează
              </button>
              <button
                onClick={handleSave}
                className="bg-green-600 hover:bg-green-700 px-4 py-2 rounded-md font-semibold"
              >
                Salvează
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
