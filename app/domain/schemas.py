from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from decimal import Decimal

class UserEnrollmentRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    first_name: str
    last_name: str

class UserProfilePayload(BaseModel):
    id: UUID
    email: EmailStr
    first_name: str
    last_name: str
    phone_number: Optional[str] = None
    is_active: bool
    is_verified: bool

    model_config = ConfigDict(from_attributes=True)

class TokenPackage(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"

class VariantProfile(BaseModel):
    id: UUID
    sku: str
    variant_name: str
    price_override: Optional[Decimal]
    stock_quantity: int
    attributes: dict
    model_config = ConfigDict(from_attributes=True)

class ProductProfile(BaseModel):
    id: UUID
    sku: str
    name: str
    slug: str
    description: str
    base_price: Decimal
    is_published: bool
    variants: List[VariantProfile] = []
    model_config = ConfigDict(from_attributes=True)

class RoleProfile(BaseModel):
    id: UUID
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)

class PermissionProfile(BaseModel):
    id: UUID
    slug: str
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)

class BrandProfile(BaseModel):
    id: UUID
    name: str
    slug: str
    logo_url: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class CategoryProfile(BaseModel):
    id: UUID
    parent_id: Optional[UUID] = None
    name: str
    slug: str
    description: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

