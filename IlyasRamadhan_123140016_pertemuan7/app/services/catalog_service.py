from sqlalchemy.exc import IntegrityError
from app.models import Category, Product


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


class CatalogService:
    def __init__(self, dbsession):
        self.db = dbsession

    # --- Category ---
    def list_categories(self):
        return self.db.query(Category).order_by(Category.id.asc()).all()

    def get_category(self, category_id):
        category = self.db.query(Category).filter(Category.id == category_id).first()
        if not category:
            raise NotFoundError(f"Category with id={category_id} not found.")
        return category

    def create_category(self, data):
        category = Category(
            name=data["name"].strip(),
            description=data.get("description"),
        )
        self.db.add(category)
        try:
            self.db.flush()
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("Category name already exists.") from exc
        self.db.refresh(category)
        return category

    def update_category(self, category_id, data):
        category = self.get_category(category_id)
        if "name" in data:
            category.name = data["name"].strip()
        if "description" in data:
            category.description = data["description"]
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ConflictError("Category name already exists.") from exc
        self.db.refresh(category)
        return category

    def delete_category(self, category_id):
        category = self.get_category(category_id)
        self.db.delete(category)
        self.db.commit()

    # --- Product ---
    def list_products(self, category_id=None):
        query = self.db.query(Product)
        if category_id is not None:
            query = query.filter(Product.category_id == category_id)
        return query.order_by(Product.id.asc()).all()

    def get_product(self, product_id):
        product = self.db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise NotFoundError(f"Product with id={product_id} not found.")
        return product

    def create_product(self, data):
        self.get_category(data["category_id"])
        product = Product(
            category_id=data["category_id"],
            name=data["name"].strip(),
            price=data["price"],
            stock=data["stock"],
        )
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update_product(self, product_id, data):
        product = self.get_product(product_id)
        if "category_id" in data:
            self.get_category(data["category_id"])
            product.category_id = data["category_id"]
        if "name" in data:
            product.name = data["name"].strip()
        if "price" in data:
            product.price = data["price"]
        if "stock" in data:
            product.stock = data["stock"]
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete_product(self, product_id):
        product = self.get_product(product_id)
        self.db.delete(product)
        self.db.commit()
