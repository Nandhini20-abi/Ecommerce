from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from app.domain.models import DBProduct
from app.repositories.base import IdentityInfrastructureRepository


class ProductRepository(IdentityInfrastructureRepository[DBProduct]):

    def __init__(self, db: Session):
        super().__init__(DBProduct, db)
    def sort_products(self, sort_by: str):
        query = self.db_session.query(DBProduct)

        if sort_by == "price_asc":
            query = query.order_by(asc(DBProduct.base_price))

        elif sort_by == "price_desc":
            query = query.order_by(desc(DBProduct.base_price))

        elif sort_by == "name_asc":
            query = query.order_by(asc(DBProduct.name))

        elif sort_by == "name_desc":
            query = query.order_by(desc(DBProduct.name))

        elif sort_by == "newest":
            query = query.order_by(desc(DBProduct.created_at))

        return query.all()



    def get_by_slug(self, slug: str):
        return (
            self.db_session.query(DBProduct)
            .filter(DBProduct.slug == slug)
            .first()
        )

    def get_by_sku(self, sku: str):
        return (
            self.db_session.query(DBProduct)
            .filter(DBProduct.sku == sku)
            .first()
        )

    def search_products(self, keyword: str):
        return (
            self.db_session.query(DBProduct)
            .filter(DBProduct.name.ilike(f"%{keyword}%"))
            .all()
        )

    def filter_products(
        self,
        brand_id=None,
        category_id=None,
    ):
        query = self.db_session.query(DBProduct)

        if brand_id:
            query = query.filter(DBProduct.brand_id == brand_id)

        if category_id:
            query = query.filter(DBProduct.category_id == category_id)

        return query.all()


