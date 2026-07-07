from sqlalchemy.orm import Session

from app.domain.models import DBProductVariant
from app.repositories.base import IdentityInfrastructureRepository


class ProductVariantRepository(IdentityInfrastructureRepository[DBProductVariant]):

    def __init__(self, db: Session):
        super().__init__(DBProductVariant, db)

    def get_by_sku(self, sku: str):
        return (
            self.db_session.query(DBProductVariant)
            .filter(DBProductVariant.sku == sku)
            .first()
        )

    def get_by_product(self, product_id):
        return (
            self.db_session.query(DBProductVariant)
            .filter(DBProductVariant.product_id == product_id)
            .all()
        )
    
