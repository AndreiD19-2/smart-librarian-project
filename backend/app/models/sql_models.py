from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Text, ForeignKey, BigInteger, Boolean, Index, Integer, Date
)
from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER, NVARCHAR
from sqlalchemy.orm import relationship
from sqlalchemy.sql import text
from app.core.db import Base  # declarative_base()

# =========================
# USERS (PK: UNIQUEIDENTIFIER)
# =========================
class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "dbo"}

    id = Column(
        UNIQUEIDENTIFIER,
        primary_key=True,
        server_default=text("NEWID()"),
        index=True,
    )
    email = Column(NVARCHAR(320), nullable=False, unique=True, index=True)
    name = Column(NVARCHAR(200), nullable=True)
    # În DB este VARCHAR(255) -> folosim String(255) ca să corespundă
    password_hash = Column(String(255), nullable=False)
    role = Column(NVARCHAR(50), nullable=False, server_default=text("'user'"))
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

    conversations = relationship(
        "Conversation",
        back_populates="user",
        cascade="all,delete",
        passive_deletes=True,
    )
    favorites = relationship(
        "Favorite",
        cascade="all,delete",
        passive_deletes=True,
    )

# =========================
# CONVERSATIONS (PK: UNIQUEIDENTIFIER; FK: users.id)
# =========================
class Conversation(Base):
    __tablename__ = "conversations"
    __table_args__ = {"schema": "dbo"}

    id = Column(
        UNIQUEIDENTIFIER,
        primary_key=True,
        server_default=text("NEWID()"),
    )
    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title = Column(NVARCHAR(300), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

    user = relationship("User", back_populates="conversations")
    messages = relationship(
        "Message", back_populates="conversation", cascade="all,delete", passive_deletes=True
    )
    recommendations = relationship(
        "Recommendation", cascade="all,delete", passive_deletes=True
    )

# =========================
# MESSAGES (PK: BIGINT IDENTITY; FK: conversations.id)
# =========================
class Message(Base):
    __tablename__ = "messages"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    conversation_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.conversations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    role = Column(NVARCHAR(20), nullable=False)  # 'user' | 'assistant' | 'tool'
    content = Column(NVARCHAR(), nullable=False)  # NVARCHAR(MAX)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

    conversation = relationship("Conversation", back_populates="messages")

# =========================
# RECOMMENDATIONS (PK: BIGINT IDENTITY; FK: conversations.id)
# =========================
class Recommendation(Base):
    __tablename__ = "recommendations"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    conversation_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.conversations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    book_title = Column(NVARCHAR(400), nullable=False)
    chroma_doc_id = Column(NVARCHAR(200), nullable=True)
    reason = Column(NVARCHAR(), nullable=True)  # NVARCHAR(MAX)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

# =========================
# FAVORITES (PK: BIGINT IDENTITY; FK: users.id)
# =========================
class Favorite(Base):
    __tablename__ = "favorites"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    book_title = Column(NVARCHAR(400), nullable=False)
    note = Column(NVARCHAR(500), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

# =========================
# SETTINGS (PK & FK: users.id)
# =========================
class Setting(Base):
    __tablename__ = "settings"
    __table_args__ = {"schema": "dbo"}

    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    tts_enabled = Column(Boolean, nullable=False, server_default=text("0"))
    stt_enabled = Column(Boolean, nullable=False, server_default=text("0"))
    language = Column(NVARCHAR(20), nullable=True)

# =========================
# LOGS (PK: BIGINT IDENTITY; FK: users.id nullable)
# =========================
class Log(Base):
    __tablename__ = "logs"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(UNIQUEIDENTIFIER, nullable=True, index=True)
    action = Column(NVARCHAR(100), nullable=False)
    # În DB ai atât [metadata] NVARCHAR(MAX) cât și [meta] NVARCHAR(MAX).
    # Evităm conflictul cu SQLAlchemy .metadata printr-un alias sigur:
    metadata_json = Column("metadata", NVARCHAR())  # NVARCHAR(MAX)
    meta = Column(NVARCHAR())                       # NVARCHAR(MAX)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

# =========================
# BILLING MODELS
# =========================
class BillingPlan(Base):
    __tablename__ = "billing_plans"
    __table_args__ = {"schema": "dbo"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(NVARCHAR(50), nullable=False, unique=True)
    name = Column(NVARCHAR(100), nullable=False)
    period = Column(String(10), nullable=False, server_default=text("'month'"))  # 'month'|'year'
    price_cents = Column(Integer, nullable=False, server_default=text("0"))
    currency = Column(String(3), nullable=False, server_default=text("'EUR'"))
    limits_json = Column(NVARCHAR(), nullable=False)    # NVARCHAR(MAX)
    features_json = Column(NVARCHAR(), nullable=False)  # NVARCHAR(MAX)
    is_active = Column(Boolean, nullable=False, server_default=text("1"))
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

class Subscription(Base):
    __tablename__ = "subscriptions"
    __table_args__ = {"schema": "dbo"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    plan_id = Column(Integer, ForeignKey("dbo.billing_plans.id"), nullable=False)
    provider = Column(NVARCHAR(30), nullable=False)  # 'stripe', 'netopia', etc.
    provider_cust_id = Column(NVARCHAR(100))
    provider_sub_id = Column(NVARCHAR(100))
    status = Column(NVARCHAR(20), nullable=False)    # 'trialing','active','past_due','canceled','incomplete'
    trial_end = Column(DateTime)
    current_period_start = Column(DateTime, nullable=False)
    current_period_end = Column(DateTime, nullable=False)
    cancel_at_period_end = Column(Boolean, nullable=False, server_default=text("0"))
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

# un singur abonament trialing/active per user (index filtrat UNIQUE)
Index(
    "UX_subscriptions_single_active",
    Subscription.user_id,
    unique=True,
    mssql_where=text("status IN (N'trialing', N'active')")
)
Index("IX_subscriptions_user", Subscription.user_id, Subscription.status)

class Payment(Base):
    __tablename__ = "payments"
    __table_args__ = {"schema": "dbo"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    subscription_id = Column(Integer, ForeignKey("dbo.subscriptions.id"))
    provider = Column(NVARCHAR(30), nullable=False)
    provider_payment_id = Column(NVARCHAR(100), nullable=False)
    amount_cents = Column(Integer, nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(NVARCHAR(20), nullable=False)  # 'succeeded','failed','refunded'
    raw_payload = Column(NVARCHAR())               # NVARCHAR(MAX)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

Index("IX_payments_user_created", Payment.user_id, Payment.created_at)

class UsageCounter(Base):
    __tablename__ = "usage_counters"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    period_start = Column(Date, nullable=False)
    period_end = Column(Date, nullable=False)
    messages_used = Column(Integer, nullable=False, server_default=text("0"))
    tts_seconds = Column(Integer, nullable=False, server_default=text("0"))
    stt_seconds = Column(Integer, nullable=False, server_default=text("0"))
    last_update = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

Index("UQ_usage_user_period", UsageCounter.user_id, UsageCounter.period_start, unique=True)
Index("IX_usage_counters_user_period", UsageCounter.user_id, UsageCounter.period_start)

class Trial(Base):
    __tablename__ = "trials"
    __table_args__ = {"schema": "dbo"}

    user_id = Column(
        UNIQUEIDENTIFIER,
        ForeignKey("dbo.users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    start_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))
    end_at = Column(DateTime)
    free_messages = Column(Integer, nullable=False, server_default=text("10"))
    messages_used = Column(Integer, nullable=False, server_default=text("0"))

class BillingLog(Base):
    __tablename__ = "billing_logs"
    __table_args__ = {"schema": "dbo"}

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(UNIQUEIDENTIFIER, ForeignKey("dbo.users.id"))
    action = Column(NVARCHAR(100), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=text("SYSUTCDATETIME()"))

# =========================
# Indexuri pentru tabelele existente
# =========================
Index("IX_conversations_user", Conversation.user_id, Conversation.created_at.desc())
Index("IX_messages_conversation", Message.conversation_id, Message.created_at)
Index(
    "IX_recommendations_conversation",
    Recommendation.conversation_id,
    Recommendation.created_at.desc(),
)
Index("IX_favorites_user", Favorite.user_id, Favorite.created_at.desc())
Index("IX_logs_user_time", Log.user_id, Log.created_at.desc())


class PasswordReset(Base):
    __tablename__ = "password_resets"
    __table_args__ = {"schema": "dbo"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(UNIQUEIDENTIFIER, ForeignKey("dbo.users.id", ondelete="CASCADE"))
    token = Column(String(100), unique=True, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    used = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
