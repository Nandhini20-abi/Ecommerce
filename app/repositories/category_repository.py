from sqlalchemy.orm import Session

from app.domain.models import DBCategory
from app.repositories.base import IdentityInfrastructureRepository


class CategoryRepository(IdentityInfrastructureRepository[DBCategory]):

    def __init__(self, db: Session):
        super().__init__(DBCategory, db)

    def get_by_slug(self, slug: str):
        return (
            self.db_session.query(DBCategory)
            .filter(DBCategory.slug == slug)
            .first()
        )

    def get_by_name(self, name: str):
        return (
            self.db_session.query(DBCategory)
            .filter(DBCategory.name == name)
            .first()
        )
    
