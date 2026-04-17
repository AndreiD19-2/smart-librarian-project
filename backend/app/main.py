# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.core.config import get_settings
# from app.routers import auth, chat
# import langdetect  # <-- import direct
# import threading
# import time
# from app.rag.ingest import ingest
# from pathlib import Path
# from app.routers import subscription, account
# from app.models import sql_models as m  # ✅ NECESAR pentru m.BillingPlan etc
# from app.core.db import get_db
# from app.routers import admin

# settings = get_settings()
# app = FastAPI(title="Smart Librarian API")

# # Forțăm încărcarea profilelor langdetect la startup
# _ = langdetect.detect("Aceasta este o propoziție de test.")
# print("[INFO] LangDetect profiles preloaded.")

# # Configurare CORS
# origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
# print("✅ CORS Origins loaded:", origins) 
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# # Routere
# app.include_router(auth.router)
# app.include_router(chat.router)
# app.include_router(subscription.router)
# app.include_router(account.router)
# app.include_router(admin.router)

# @app.get("/health")
# def health_check():
#     return {"status": "ok"}

# def auto_ingest(interval=600):
#     last_mtime = None
#     data_path = Path(__file__).parent.parent / "data" / "summaries.json"
#     while True:
#         try:
#             mtime = data_path.stat().st_mtime
#             if last_mtime is None or mtime != last_mtime:
#                 print("[INFO] Detected change in summaries.json, running ingest...")
#                 ingest()
#                 last_mtime = mtime
#         except Exception as e:
#             print(f"[ERROR] Auto-ingest failed: {e}")
#         time.sleep(interval)

# # Pornește thread-ul la startup
# threading.Thread(target=auto_ingest, daemon=True).start()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import threading
import time
import langdetect

from app.core.config import get_settings
from app.models import sql_models as m  # necesar pentru importul tabelelor
from app.core.db import get_db
from app.rag.ingest import ingest

# === Routere (3-tier architecture) ===
from app.routers import (
    auth_router as auth,
    chat_router as chat,
    subscription_router as subscription,
    account_router as account,
    admin_router as admin,
)

# === Configurare aplicație ===
settings = get_settings()
app = FastAPI(title="Smart Librarian API", version="2.0")

# === Preîncărcare profile LangDetect ===
_ = langdetect.detect("Aceasta este o propoziție de test.")
print("[INFO] LangDetect profiles preloaded successfully.")

# === Configurare CORS ===
origins = [o.strip() for o in settings.CORS_ORIGINS.split(",") if o.strip()]
print("✅ CORS Origins loaded:", origins)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === Înregistrare routere ===
app.include_router(auth.router)
app.include_router(account.router)
app.include_router(subscription.router)
app.include_router(chat.router)
app.include_router(admin.router)


# === Healthcheck simplu ===
@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok", "version": "2.0"}


# === Funcție de auto-ingest RAG ===
def auto_ingest(interval: int = 600):
    """
    Monitorizează modificările din fișierul data/summaries.json și rulează ingest automat.
    """
    last_mtime = None
    data_path = Path(__file__).parent.parent / "data" / "summaries.json"

    while True:
        try:
            if data_path.exists():
                mtime = data_path.stat().st_mtime
                if last_mtime is None or mtime != last_mtime:
                    print("[INFO] Detected change in summaries.json, running ingest...")
                    ingest()
                    last_mtime = mtime
            else:
                print("[WARN] summaries.json file not found, skipping ingest check.")
        except Exception as e:
            print(f"[ERROR] Auto-ingest failed: {e}")
        time.sleep(interval)


# === Pornire thread background pentru ingest ===
threading.Thread(target=auto_ingest, daemon=True).start()

print("🚀 Smart Librarian API started with subscription logic and 3-layer architecture.")
