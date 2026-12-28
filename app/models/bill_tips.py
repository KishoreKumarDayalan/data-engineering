from typing import Optional

from sqlalchemy import Identity, Integer, String
from sqlalchemy.dialects.postgresql import DOUBLE_PRECISION, TEXT
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class BillTip(Base):
    __tablename__ = "bill_tips"

    id: Mapped[int] = mapped_column(Integer, Identity(always=False), primary_key=True)
    total_bill: Mapped[Optional[float]] = mapped_column(DOUBLE_PRECISION(), nullable=True)
    tip: Mapped[Optional[float]] = mapped_column(DOUBLE_PRECISION(), nullable=True)
    sex: Mapped[Optional[str]] = mapped_column(TEXT(), nullable=True)
    smoker: Mapped[Optional[str]] = mapped_column(TEXT(), nullable=True)
    day: Mapped[Optional[str]] = mapped_column(TEXT(), nullable=True)
    time: Mapped[Optional[str]] = mapped_column(TEXT(), nullable=True)
    size: Mapped[Optional[int]] = mapped_column(Integer(), nullable=True)
