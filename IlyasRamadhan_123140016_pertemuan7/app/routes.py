def includeme(config):
    config.add_route("categories", "/api/categories")
    config.add_route("category_detail", "/api/categories/{id}")

    config.add_route("products", "/api/products")
    config.add_route("product_detail", "/api/products/{id}")
