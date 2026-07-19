from typing import List, Optional
from datetime import datetime
from utils.database import Base
from sqlalchemy import String, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, func


class NotificationType(Base):

    __tablename__ = "notification_types"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    max_retries: Mapped[int] = mapped_column(default=1)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())
    

class NotificationProvider(Base):

    __tablename__ = "notification_providers"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())


class NotificationState(Base):

    __tablename__ = "notification_states"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())


class NotificationPriority(Base):

    __tablename__ = "notification_priorities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())


class Notification(Base):

    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(primary_key=True)
    request_id: Mapped[str] = mapped_column(String(500), unique=True, index=True) #idempotent key
    client_id: Mapped[Optional[int]] = mapped_column()
    type_id: Mapped[int] = mapped_column(ForeignKey("notification_types.id"))
    provider_id: Mapped[int] = mapped_column(ForeignKey("notification_providers.id"))
    scheduled_at: Mapped[Optional[datetime]] = mapped_column()
    provider_message_id: Mapped[Optional[str]] = mapped_column()
    priority_id: Mapped[int] = mapped_column(ForeignKey("notification_priorities.id"))
    destination: Mapped[str] = mapped_column(String(500))
    payload: Mapped[dict] = mapped_column(JSON())
    state_id: Mapped[int] = mapped_column(ForeignKey("notification_states.id"))
    retry_count: Mapped[int] = mapped_column(default=0)

    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())
    processed_at: Mapped[Optional[datetime]] = mapped_column()
    last_error: Mapped[Optional[str]] = mapped_column()

    type: Mapped["NotificationType"] = relationship()
    provider: Mapped["NotificationProvider"] = relationship()
    priority: Mapped["NotificationPriority"] = relationship()
    state: Mapped["NotificationState"] = relationship()


class NotificationAttemptStatus(Base):

    __tablename__ = "notification_attempt_statuses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(500), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())


class NotificationAttempt(Base):

    __tablename__ = "notification_attempts"

    id: Mapped[int] = mapped_column(primary_key=True)
    notification_id: Mapped[int] = mapped_column(ForeignKey("notifications.id"))
    attempt: Mapped[int] = mapped_column(default=1)
    status: Mapped[int] = mapped_column(ForeignKey("notification_attempt_statuses.id"))
    error: Mapped[Optional[str]] = mapped_column()
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())


class NotificationEvent(Base):

    __tablename__ = "notification_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    notification_id: Mapped[int] = mapped_column(ForeignKey("notifications.id"))
    previous_state_id: Mapped[Optional[int]] = mapped_column(ForeignKey("notification_states.id"))
    current_state_id: Mapped[Optional[int]] = mapped_column(ForeignKey("notification_states.id"))
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[Optional[datetime]] = mapped_column(onupdate=func.now(), server_default=func.now())

