from __future__ import annotations
from datetime import datetime
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class Library(Base):
    __tablename__ = "libraries"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    region_type: Mapped[str] = mapped_column(String(50), default="Tuman")
    director: Mapped[str] = mapped_column(String(255), default="")
    ict_head: Mapped[str] = mapped_column(String(255), default="")
    ict_specialist: Mapped[str] = mapped_column(String(255), default="")
    phone: Mapped[str] = mapped_column(String(50), default="")
    email: Mapped[str] = mapped_column(String(180), default="")
    address: Mapped[str] = mapped_column(String(500), default="")
    website: Mapped[str] = mapped_column(String(255), default="")
    telegram: Mapped[str] = mapped_column(String(255), default="")
    internet_provider: Mapped[str] = mapped_column(String(180), default="")
    internet_speed: Mapped[str] = mapped_column(String(80), default="")
    status: Mapped[str] = mapped_column(String(50), default="Ogohlantirish")
    score: Mapped[int] = mapped_column(Integer, default=70)
    users: Mapped[list["User"]] = relationship(back_populates="library")
    assets: Mapped[list["Asset"]] = relationship(back_populates="library")

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(255))
    username: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(50), default="specialist")
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    library_id: Mapped[int | None] = mapped_column(ForeignKey("libraries.id"), nullable=True)
    phone: Mapped[str] = mapped_column(String(50), default="")
    email: Mapped[str] = mapped_column(String(180), default="")
    job_title: Mapped[str] = mapped_column(String(180), default="")
    must_change_password: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[str] = mapped_column(String(30), default="")
    library: Mapped[Library | None] = relationship(back_populates="users")

class Asset(Base):
    __tablename__ = "assets"
    id: Mapped[int] = mapped_column(primary_key=True)
    library_id: Mapped[int] = mapped_column(ForeignKey("libraries.id"), index=True)
    category: Mapped[str] = mapped_column(String(80))
    name: Mapped[str] = mapped_column(String(255))
    brand: Mapped[str] = mapped_column(String(120), default="")
    model: Mapped[str] = mapped_column(String(120), default="")
    inventory_number: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    serial_number: Mapped[str] = mapped_column(String(160), default="")
    condition: Mapped[str] = mapped_column(String(50), default="Ishlaydi")
    lifecycle_status: Mapped[str] = mapped_column(String(50), default="Foydalanishda")
    room: Mapped[str] = mapped_column(String(120), default="")
    responsible_person: Mapped[str] = mapped_column(String(255), default="")
    ip_address: Mapped[str] = mapped_column(String(80), default="")
    specifications: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[str] = mapped_column(String(30), default="")
    library: Mapped[Library] = relationship(back_populates="assets")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int | None] = mapped_column(nullable=True)
    action: Mapped[str] = mapped_column(String(80))
    entity: Mapped[str] = mapped_column(String(80))
    entity_id: Mapped[int | None] = mapped_column(nullable=True)
    details: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[str] = mapped_column(String(30), default=lambda: datetime.now().isoformat(timespec="seconds"))
