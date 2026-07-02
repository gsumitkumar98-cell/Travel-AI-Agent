from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.db.base import BaseModel
from typing import List

class Role(BaseModel):

    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(
    String(100),
    unique=True,
    index=True,
    nullable=False,
)

    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    employees: Mapped[List["Employee"]] = relationship(
    back_populates="role"
)