import React, { useEffect, useRef, useState } from "react";
// import { me } from "@/api/auth";
import { sendChat } from "@/api/chat";
import { checkRemaining, consumeAttempt } from "@/api/subscription";
import ChatMessage from "@/components/ChatMessage";
import MessageInput from "@/components/MessageInput";

export default function ChatPage() {
  const [convId, setConvId] = useState(localStorage.getItem("convId"));
  const [msgs, setMsgs] = useState([
    { role: "assistant", content: "Salut! Spune-mi ce carte cauți 📚✨" },
  ]);
  const [loading, setLoading] = useState(false);
  const [locked, setLocked] = useState(false);
  const listRef = useRef(null);

  useEffect(() => {
    me().catch(() => (window.location.href = "/login"));
  }, []);

  useEffect(() => {
    if (listRef.current)
      listRef.current.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" });
  }, [msgs.length]);

  async function onSend(text) {
    if (!text || locked) return;
    setMsgs((m) => [...m, { role: "user", content: text }]);
    setLoading(true);

    try {
      // ✅ 1. Verifică dacă userul mai are încercări disponibile
      await checkRemaining();

      // ✅ 2. Consumă o încercare
      await consumeAttempt();

      // ✅ 3. Trimite mesajul
      const res = await sendChat({ message: text, conversationId: convId });
      setConvId(res.conversation_id);
      localStorage.setItem("convId", res.conversation_id);
      setMsgs((m) => [...m, { role: "assistant", content: res.answer }]);
    } catch (err) {
      const detail = err.response?.data?.detail || "Limita atinsă sau eroare chat.";
      setMsgs((m) => [...m, { role: "assistant", content: `⚠️ ${detail}` }]);
      if (detail.includes("limita") || err.response?.status === 403) setLocked(true);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="container py-6 grid gap-4 h-[calc(100vh-64px)]">
      <div ref={listRef} className="card p-4 overflow-y-auto">
        <div className="grid gap-3">
          {msgs.map((m, i) => <ChatMessage key={i} role={m.role} content={m.content} />)}
          {loading && <ChatMessage role="assistant" content="Se generează răspunsul..." />}
        </div>
      </div>

      <div className="card p-3 md:p-4 sticky bottom-4">
        <div className="bg-gradient-to-tr from-cyan-400/10 via-fuchsia-500/10 to-emerald-400/10 rounded-[14px] p-3">
          <MessageInput onSend={onSend} disabled={loading || locked} />
          {locked && (
            <div className="text-red-400 text-sm mt-2">
              Ai atins limita abonamentului. <a href="/plans" className="underline">Upgradează-ți planul</a>.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
