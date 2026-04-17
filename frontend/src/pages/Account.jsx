import { useEffect, useState } from "react";
import { fetchProfile, changePassword, fetchOverview } from "@/api/account";

export default function AccountPage() {
  const [profile, setProfile] = useState(null);
  const [overview, setOverview] = useState(null);
  const [oldPass, setOldPass] = useState("");
  const [newPass, setNewPass] = useState("");
  const [saving, setSaving] = useState(false);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    (async () => {
      try {
        const [p, o] = await Promise.all([fetchProfile(), fetchOverview()]);
        setProfile(p);
        setOverview(o);
      } catch (err) {
        console.error("[Account] load error:", err);
      }
    })();
  }, []);

  const onChangePassword = async (e) => {
    e.preventDefault();
    setSaving(true);
    setMsg("");
    try {
      await changePassword(oldPass, newPass);
      setMsg("✅ Parola a fost schimbată cu succes.");
      setOldPass("");
      setNewPass("");
    } catch (err) {
      setMsg(err.response?.data?.detail || "❌ Eroare la schimbarea parolei.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-800 text-gray-100 p-6 space-y-8">
      <h1 className="text-3xl font-bold text-white border-b border-slate-700 pb-2">
        Contul meu
      </h1>

      {/* === Profil === */}
      <section className="bg-slate-800/80 rounded-2xl shadow-lg p-6 backdrop-blur-md border border-slate-700">
        <h2 className="text-lg font-semibold mb-3 text-blue-400">Profil</h2>
        {profile ? (
          <ul className="text-sm space-y-1 text-gray-300">
            <li><span className="font-medium text-gray-100">Email:</span> {profile.email}</li>
            <li><span className="font-medium text-gray-100">Nume:</span> {profile.name || "-"}</li>
            <li><span className="font-medium text-gray-100">Rol:</span> {profile.role}</li>
            <li><span className="font-medium text-gray-100">Creat:</span> {new Date(profile.created_at).toLocaleString()}</li>
          </ul>
        ) : (
          <div className="text-gray-400">Se încarcă…</div>
        )}
      </section>

      {/* === Abonament === */}
      <section className="bg-slate-800/80 rounded-2xl shadow-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-3 text-blue-400">Abonament</h2>
        {overview?.subscription ? (
          <div className="text-sm text-gray-300">
            <div><b className="text-gray-100">Plan:</b> {overview.subscription.plan}</div>
            <div><b className="text-gray-100">Status:</b> 
              <span className={`ml-1 px-2 py-0.5 rounded-full text-xs font-semibold 
                ${overview.subscription.status === "active" 
                  ? "bg-green-500/20 text-green-400 border border-green-500/40"
                  : "bg-yellow-500/20 text-yellow-400 border border-yellow-500/40"
                }`}>
                {overview.subscription.status}
              </span>
            </div>
            <div>
              <b className="text-gray-100">Valabil până la:</b>{" "}
              {new Date(overview.subscription.current_period_end).toLocaleString()}
            </div>
          </div>
        ) : (
          <div className="text-sm text-gray-400">Nu ai niciun abonament activ.</div>
        )}
      </section>

      {/* === Consum === */}
      <section className="bg-slate-800/80 rounded-2xl shadow-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-3 text-blue-400">Consum (luna curentă)</h2>
        {overview?.usage ? (
          <div className="grid grid-cols-3 gap-4 text-center">
            <div className="p-3 bg-slate-900/60 rounded-lg border border-slate-700 hover:border-blue-500 transition">
              <p className="text-2xl font-bold text-blue-400">{overview.usage.messages_used}</p>
              <p className="text-xs text-gray-400">Mesaje</p>
            </div>
            <div className="p-3 bg-slate-900/60 rounded-lg border border-slate-700 hover:border-blue-500 transition">
              <p className="text-2xl font-bold text-blue-400">{overview.usage.tts_seconds}</p>
              <p className="text-xs text-gray-400">TTS (secunde)</p>
            </div>
            <div className="p-3 bg-slate-900/60 rounded-lg border border-slate-700 hover:border-blue-500 transition">
              <p className="text-2xl font-bold text-blue-400">{overview.usage.stt_seconds}</p>
              <p className="text-xs text-gray-400">STT (secunde)</p>
            </div>
          </div>
        ) : (
          <div className="text-gray-400">Se încarcă…</div>
        )}
      </section>

      {/* === Schimbare parolă === */}
      <section className="bg-slate-800/80 rounded-2xl shadow-lg p-6 border border-slate-700">
        <h2 className="text-lg font-semibold mb-3 text-blue-400">Schimbare parolă</h2>
        <form onSubmit={onChangePassword} className="space-y-4">
          <input
            type="password"
            className="border border-slate-600 bg-slate-900/70 text-gray-100 p-3 rounded-lg w-full focus:ring-2 focus:ring-blue-500 outline-none placeholder-gray-500 transition"
            placeholder="Parola veche"
            value={oldPass}
            onChange={(e) => setOldPass(e.target.value)}
            required
          />
          <input
            type="password"
            className="border border-slate-600 bg-slate-900/70 text-gray-100 p-3 rounded-lg w-full focus:ring-2 focus:ring-blue-500 outline-none placeholder-gray-500 transition"
            placeholder="Parola nouă"
            value={newPass}
            onChange={(e) => setNewPass(e.target.value)}
            required
            minLength={8}
          />
          <button
            type="submit"
            disabled={saving}
            className={`px-5 py-2 rounded-lg font-semibold text-white 
              ${saving
                ? "bg-blue-800 cursor-not-allowed opacity-70"
                : "bg-blue-600 hover:bg-blue-700 transition"
              }`}
          >
            {saving ? "Se salvează…" : "Salvează"}
          </button>
          {!!msg && (
            <div
              className={`text-sm mt-2 px-3 py-2 rounded-md ${
                msg.startsWith("✅")
                  ? "bg-green-900/40 text-green-400 border border-green-700"
                  : "bg-red-900/40 text-red-400 border border-red-700"
              }`}
            >
              {msg}
            </div>
          )}
        </form>
      </section>
    </div>
  );
}
