import uuid
from sqlalchemy import Column, String, Boolean, Numeric, Integer, ForeignKey, JSON, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship 
from sqlalchemy.sql import func
from app.database import Base

# class DBUser(Base):
#     __tablename__ = "users"
#     id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     email = Column(String, unique=True, nullable=False, index=True)
#     password_hash = Column(String, nullable=False)
#     first_name = Column(String, nullable=False)
#     last_name = Column(String, nullable=False)
#     is_active = Column(Boolean, default=True, nullable=False)

# class DBProduct(Base):
#     __tablename__ = "products"
#     id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     sku = Column(String, unique=True, nullable=False, index=True)
#     name = Column(String, nullable=False)
#     slug = Column(String, unique=True, nullable=False)
#     description = Column(String, nullable=False)
#     base_price = Column(Numeric(12, 2), nullable=False)
#     is_published = Column(Boolean, default=False, nullable=False)
#     variants = relationship("DBProductVariant", back_populates="product", cascade="all, delete-orphan")

# class DBProductVariant(Base):
#     __tablename__ = "product_variants"
#     id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     product_id = Column(UUID(as_uuid=True), ForeignKey("products.id", ondelete="CASCADE"), nullable=False)
#     sku = Column(String, unique=True, nullable=False, index=True)
#     variant_name = Column(String, nullable=False)
#     price_override = Column(Numeric(12, 2), nullable=True)
#     stock_quantity = Column(Integer, default=0, nullable=False)
#     attributes = Column(JSON, default=dict, nullable=False)
#     product = relationship("DBProduct", back_populates="variants")

class DBRole(Base):
    __tablename__ = "roles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

class DBPermission(Base):
    __tablename__ = "permissions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slug = Column(String(100), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)



class DBUser(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    role_id = Column(
        UUID(as_uuid=True),
        ForeignKey("roles.id"),
        nullable=True
    )

    email = Column(String(255), unique=True, nullable=False, index=True)

    password_hash = Column(String(255), nullable=False)

    first_name = Column(String(100), nullable=False)

    last_name = Column(String(100), nullable=False)

    phone_number = Column(String(30))

    is_active = Column(Boolean, default=True)

    is_verified = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    role = relationship("DBRole")

class DBBrand(Base):
    __tablename__ = "brands"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    slug = Column(String(120), unique=True, nullable=False)
    logo_url = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class DBCategory(Base):
    __tablename__ = "categories"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    parent_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categories.id", ondelete="SET NULL"),
        nullable=True
    )

    name = Column(String(100), nullable=False)
    slug = Column(String(120), unique=True, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

class DBProduct(Base):
    __tablename__ = "products"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    brand_id = Column(
        UUID(as_uuid=True),
        ForeignKey("brands.id", ondelete="SET NULL")
    )

    category_id = Column(
        UUID(as_uuid=True),
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False
    )

    sku = Column(String(100), unique=True, nullable=False)

    name = Column(String(255), nullable=False)

    slug = Column(String(255), unique=True, nullable=False)

    description = Column(Text, nullable=False)

    base_price = Column(Numeric(12, 2), nullable=False)

    is_published = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    variants = relationship(
        "DBProductVariant",
        back_populates="product",
        cascade="all, delete-orphan"
    )

class DBProductVariant(Base):
    __tablename__ = "product_variants"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False
    )

    sku = Column(String(100), unique=True, nullable=False)

    variant_name = Column(String(150), nullable=False)

    price_override = Column(Numeric(12, 2))

    stock_quantity = Column(Integer, default=0)

    attributes = Column(JSON, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    product = relationship("DBProduct", back_populates="variants")



