from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.db.base import BaseModel

from typing import List
class Department(BaseModel):

    __tablename__ = "departments"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    company_id: Mapped[int] = mapped_column(
    ForeignKey(
        "companies.id",
        ondelete="CASCADE",
    )
)

    company: Mapped["Company"] = relationship(
        "Company",
        back_populates="departments",
    )

    employees: Mapped[List["Employee"]] = relationship(
        "Employee",
        back_populates="department",
    )