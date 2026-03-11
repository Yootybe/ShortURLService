from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String
from .database import Base

class Link(Base):
    __tablename__ = "links"

    id: Mapped[int]           = mapped_column(Integer, primary_key = True, index = True)
    short_id: Mapped[str]     = mapped_column(String(10), unique = True, index = True)
    original_url: Mapped[str] = mapped_column(String)
    clicks: Mapped[int]       = mapped_column(Integer, default=0)