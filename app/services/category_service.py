from uuid import UUID

from app.domain.models import DBCategory
from app.domain.schemas import CategoryCreate, CategoryUpdate
from app.repositories.category_repository import CategoryRepository


class CategoryService:

    def __init__(self, repository: CategoryRepository):
        self.repository = repository

    def get_all(self, offset: int = 0, limit: int = 20):
        return self.repository.fetch_all(offset, limit)

    def get_by_id(self, category_id: UUID):
        return self.repository.fetch_by_id(category_id)

    def create(self, payload: CategoryCreate):

        if self.repository.get_by_slug(payload.slug):
            raise ValueError("Category slug already exists")

        if self.repository.get_by_name(payload.name):
            raise ValueError("Category name already exists")

        category = DBCategory(
            parent_id=payload.parent_id,
            name=payload.name,
            slug=payload.slug,
            description=payload.description,
            is_active=payload.is_active
        )

        return self.repository.persist(category)

    def update(self, category: DBCategory, payload: CategoryUpdate):

        if payload.parent_id is not None:
            category.parent_id = payload.parent_id

        if payload.name is not None:
            category.name = payload.name

        if payload.slug is not None:
            category.slug = payload.slug

        if payload.description is not None:
            category.description = payload.description

        if payload.is_active is not None:
            category.is_active = payload.is_active

        self.repository.update()

        return category

    def delete(self, category: DBCategory):
        self.repository.drop(category)