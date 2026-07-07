from uuid import UUID

from app.domain.models import DBBrand
from app.domain.schemas import BrandCreate, BrandUpdate
from app.repositories.brand_repository import BrandRepository


class BrandService:

    def __init__(self, repository: BrandRepository):
        self.repository = repository

    def get_all(self, offset: int = 0, limit: int = 20):
        return self.repository.fetch_all(offset, limit)

    def get_by_id(self, brand_id: UUID):
        return self.repository.fetch_by_id(brand_id)

    def create(self, payload: BrandCreate):

        if self.repository.get_by_slug(payload.slug):
            raise ValueError("Brand slug already exists")
       
        if self.repository.get_by_name(payload.name):
            raise ValueError("Brand name already exists")

        brand = DBBrand(
            name=payload.name,
            slug=payload.slug,
            logo_url=payload.logo_url,
        )

        return self.repository.persist(brand)

    def update(self, brand: DBBrand, payload: BrandUpdate):

        if payload.name is not None:
            brand.name = payload.name

        if payload.slug is not None:
            brand.slug = payload.slug

        if payload.logo_url is not None:
            brand.logo_url = payload.logo_url

        self.repository.update()

        return brand

    def delete(self, brand: DBBrand):
        self.repository.drop(brand)
        