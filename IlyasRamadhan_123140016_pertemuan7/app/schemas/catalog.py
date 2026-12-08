from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    description = fields.Str(allow_none=True)


class ProductSchema(Schema):
    id = fields.Int(dump_only=True)
    category_id = fields.Int(required=True, strict=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=150))
    price = fields.Decimal(required=True, as_string=False, validate=validate.Range(min=0))
    stock = fields.Int(required=True, strict=True, validate=validate.Range(min=0))
    category_name = fields.Str(attribute="category.name", dump_only=True)


category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)
category_update_schema = CategorySchema(partial=True)

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)
product_update_schema = ProductSchema(partial=True)
