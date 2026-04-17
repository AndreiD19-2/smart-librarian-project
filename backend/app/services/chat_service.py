from sqlalchemy.orm import Session
from app.models import sql_models as m
from app.models import schema as s
from app.repository import chat_repository as repo
from app.core.openai_client import chat_complete
from app.rag import retriever

SYSTEM_PROMPT = "You are Smart Librarian. Answer only with book info from context."


class ChatService:
    def __init__(self, db: Session):
        self.db = db

    def process_chat(self, user: m.User, req: s.ChatRequest) -> s.ChatResponse:
        """
        Rulează fluxul complet de chat:
        1️⃣ Caută conversația existentă sau creează una nouă.
        2️⃣ Recuperează contextul RAG.
        3️⃣ Trimite mesajul către modelul OpenAI.
        4️⃣ Salvează mesajele (user + assistant) în DB.
        5️⃣ Returnează răspunsul.
        """
        # 1️⃣ Găsește sau creează conversația
        conv = repo.get_conversation(self.db, req.conversation_id) if req.conversation_id else None
        if not conv:
            conv = repo.create_conversation(self.db, user.id, title=req.message[:80])

        # 2️⃣ Context RAG
        rag_result = retriever.similar(req.message, k=6)
        docs = rag_result["documents"][0] if rag_result["documents"] else []
        context = "\n---\n".join(docs)

        # 3️⃣ Trimite la OpenAI
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nUser query: {req.message}"}
        ]
        result = chat_complete(messages)
        answer = result["text"]

        # 4️⃣ Salvează mesajele
        repo.add_message(self.db, conv.id, "user", req.message)
        repo.add_message(self.db, conv.id, "assistant", answer)
        self.db.commit()

        # 5️⃣ Returnează răspunsul formatat
        return s.ChatResponse(conversation_id=conv.id, answer=answer, title=conv.title)
