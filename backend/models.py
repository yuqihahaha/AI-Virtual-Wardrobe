from sqlalchemy import CheckConstraint, Identity, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class GarmentRecord(Base):
    __tablename__ = "garments"

    __table_args__ = (
        CheckConstraint(
            "category IN ('top', 'bottom', 'shoes')",
            name="valid_garment_category",
        ),
        CheckConstraint(
            "length(trim(name)) > 0",
            name="nonempty_garment_name",
        ),
    )

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[str] = mapped_column(String(200))
    image_url: Mapped[str] = mapped_column(Text, default="")