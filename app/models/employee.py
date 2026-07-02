from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.db.base import BaseModel


class Employee(BaseModel):

    __tablename__ = "employees"

    employee_code: Mapped[str] = mapped_column(
    String(20),
    unique=True,
    index=True,
    nullable=False,
)

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
    String(255),
    unique=True,
    index=True,
    nullable=False,
)

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    company_id: Mapped[int] = mapped_column(
       ForeignKey(
    "companies.id",
    ondelete="CASCADE",
)
    )

    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id")
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id")
    )

    company: Mapped["Company"]  = relationship(
        back_populates="employees",
    )

    department: Mapped["Department"]  = relationship(
        back_populates="employees",
    )

    role: Mapped["Role"] = relationship(
        back_populates="employees",
    )