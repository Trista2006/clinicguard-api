from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class AuditLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    user_id: int = Field(foreign_key="user.id")

    action: str = Field(
        min_length=3,
        max_length=100
    )

    entity: str = Field(
        min_length=2,
        max_length=50
    )

    entity_id: Optional[int] = None

    timestamp: datetime = Field(
        default_factory=datetime.utcnow
    )

    details: Optional[str] = None