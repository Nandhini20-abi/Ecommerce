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
    
    brand: BrandProfile | None = None
    category: CategoryProfile


    variants: List[VariantProfile] = []
    model_config = ConfigDict(from_attributes=True)

class ProductCreate(BaseModel):
    brand_id: Optional[UUID] = None
    category_id: UUID

    sku: str = Field(..., min_length=3, max_length=100)
    name: str = Field(..., min_length=2, max_length=255)
    slug: str = Field(..., min_length=2, max_length=255)
    description: str

    base_price: Decimal

    is_published: bool = False


class ProductUpdate(BaseModel):
    brand_id: Optional[UUID] = None
    category_id: Optional[UUID] = None

    sku: Optional[str] = None
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None

    base_price: Optional[Decimal] = None

    is_published: Optional[bool] = None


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

class BrandCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    slug: str = Field(..., min_length=2, max_length=120)
    logo_url: Optional[str] = None


class BrandUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    slug: Optional[str] = Field(None, min_length=2, max_length=120)
    logo_url: Optional[str] = None

class CategoryProfile(BaseModel):
    id: UUID
    parent_id: Optional[UUID] = None
    name: str
    slug: str
    description: Optional[str] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

class CategoryCreate(BaseModel):
    parent_id: Optional[UUID] = None
    name: str = Field(..., min_length=2, max_length=100)
    slug: str = Field(..., min_length=2, max_length=120)
    description: Optional[str] = None
    is_active: bool = True


class CategoryUpdate(BaseModel):
    parent_id: Optional[UUID] = None
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    slug: Optional[str] = Field(None, min_length=2, max_length=120)
    description: Optional[str] = None
    is_active: Optional[bool] = None

class ProductVariantCreate(BaseModel):
    product_id: UUID
    sku: str
    variant_name: str
    price_override: Optional[Decimal] = None
    stock_quantity: int
    attributes: dict = {}

class ProductVariantUpdate(BaseModel):
    sku: Optional[str] = None
    variant_name: Optional[str] = None
    price_override: Optional[Decimal] = None
    stock_quantity: Optional[int] = None
    attributes: Optional[dict] = None

class ProductVariantProfile(BaseModel):
    id: UUID
    product_id: UUID
    sku: str
    variant_name: str
    price_override: Optional[Decimal]
    stock_quantity: int
    attributes: dict

    model_config = ConfigDict(from_attributes=True)



