from sqlalchemy.orm import Session

from app.domain.models import DBProduct
from app.repositories.base import IdentityInfrastructureRepository


class ProductRepository(IdentityInfrastructureRepository[DBProduct]):
    def __init__(self, db: Session):
        super().__init__(DBProduct, db)

    def search_products(self, keyword: str):
        return (
            self.db_session.query(DBProduct)
            .filter(DBProduct.name.ilike(f"%{keyword}%"))
            .all()
        )


