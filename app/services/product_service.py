from uuid import UUID

from app.domain.models import DBProduct
from app.domain.schemas import ProductCreate, ProductUpdate
from app.repositories.product_repository import ProductRepository


class ProductService:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def get_all(self, offset: int = 0, limit: int = 20):
        return self.repository.fetch_all(offset, limit)

    def get_by_id(self, product_id: UUID):
        return self.repository.fetch_by_id(product_id)

    def create(self, payload: ProductCreate):

        if self.repository.get_by_slug(payload.slug):
            raise ValueError("Product slug already exists")

        if self.repository.get_by_sku(payload.sku):
            raise ValueError("Product SKU already exists")

        product = DBProduct(
            brand_id=payload.brand_id,
            category_id=payload.category_id,
            sku=payload.sku,
            name=payload.name,
            slug=payload.slug,
            description=payload.description,
            base_price=payload.base_price,
            is_published=payload.is_published
        )

        return self.repository.persist(product)

    def update(self, product: DBProduct, payload: ProductUpdate):

        if payload.brand_id is not None:
            product.brand_id = payload.brand_id

        if payload.category_id is not None:
            product.category_id = payload.category_id

        if payload.sku is not None:
            product.sku = payload.sku

        if payload.name is not None:
            product.name = payload.name

        if payload.slug is not None:
            product.slug = payload.slug

        if payload.description is not None:
            product.description = payload.description

        if payload.base_price is not None:
            product.base_price = payload.base_price

        if payload.is_published is not None:
            product.is_published = payload.is_published

        self.repository.update()

        return product

    def delete(self, product: DBProduct):
        self.repository.drop(product)

