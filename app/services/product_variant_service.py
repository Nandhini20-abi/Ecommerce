from uuid import UUID

from app.domain.models import DBProductVariant
from app.domain.schemas import ProductVariantCreate, ProductVariantUpdate
from app.repositories.product_variant_repository import ProductVariantRepository
from app.repositories.product_repository import ProductRepository


class ProductVariantService:

    def __init__(
        self,
        variant_repository: ProductVariantRepository,
        product_repository: ProductRepository
    ):
        self.variant_repository = variant_repository
        self.product_repository = product_repository

    def get_all(self, offset: int = 0, limit: int = 20):
        return self.variant_repository.fetch_all(offset, limit)

    def get_by_id(self, variant_id: UUID):
        return self.variant_repository.fetch_by_id(variant_id)

    def create(self, payload: ProductVariantCreate):

        # Check product exists
        product = self.product_repository.fetch_by_id(payload.product_id)

        if not product:
            raise ValueError("Product not found")

        # Check SKU already exists
        if self.variant_repository.get_by_sku(payload.sku):
            raise ValueError("Variant SKU already exists")

        variant = DBProductVariant(
            product_id=payload.product_id,
            sku=payload.sku,
            variant_name=payload.variant_name,
            price_override=payload.price_override,
            stock_quantity=payload.stock_quantity,
            attributes=payload.attributes
        )

        return self.variant_repository.persist(variant)

    def update(self, variant: DBProductVariant, payload: ProductVariantUpdate):

        if payload.sku is not None:
            variant.sku = payload.sku

        if payload.variant_name is not None:
            variant.variant_name = payload.variant_name

        if payload.price_override is not None:
            variant.price_override = payload.price_override

        if payload.stock_quantity is not None:
            variant.stock_quantity = payload.stock_quantity

        if payload.attributes is not None:
            variant.attributes = payload.attributes

        self.variant_repository.update()

        return variant

    def delete(self, variant: DBProductVariant):
        self.variant_repository.drop(variant)