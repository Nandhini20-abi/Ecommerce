from sqlalchemy.orm import Session

from app.domain.models import DBBrand
from app.repositories.base import IdentityInfrastructureRepository


class BrandRepository(IdentityInfrastructureRepository[DBBrand]):

    def __init__(self, db: Session):
        super().__init__(DBBrand, db)

    def get_by_slug(self, slug: str):
        return (
            self.db_session.query(DBBrand)
            .filter(DBBrand.slug == slug)
            .first()
        )
    def get_by_name(self, name: str):
        return (
            self.db_session.query(DBBrand)
            .filter(DBBrand.name == name)
            .first()
        )
    
    


