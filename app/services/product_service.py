from app.repositories.product_repository import ProductRepository


class ProductService:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def get_all_products(self, offset: int, limit: int):
        return self.repository.fetch_all(offset, limit)

    def search_products(self, keyword: str):
        return self.repository.search_products(keyword)