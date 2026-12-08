import json
from marshmallow import ValidationError
from pyramid.response import Response
from pyramid.view import view_config

from app.schemas import (
    categories_schema,
    category_schema,
    category_update_schema,
    product_schema,
    product_update_schema,
    products_schema,
)
from app.services import CatalogService, ConflictError, NotFoundError


def _json_response(payload, status=200):
    return Response(
        json_body=json.loads(json.dumps(payload, default=str)),
        status=status,
    )


def _parse_json_body(request):
    try:
        body = request.json_body
    except ValueError:
        return None, _json_response({"error": "Request body must be valid JSON."}, status=400)
    if not isinstance(body, dict):
        return None, _json_response({"error": "Request body must be a JSON object."}, status=400)
    return body, None


def _parse_int_id(raw_id):
    try:
        value = int(raw_id)
        if value <= 0:
            raise ValueError()
        return value, None
    except ValueError:
        return None, _json_response({"error": "ID must be a positive integer."}, status=400)


# --- Category Views ---
@view_config(route_name="categories", request_method="GET")
def list_categories(request):
    service = CatalogService(request.dbsession)
    items = service.list_categories()
    return _json_response({"data": categories_schema.dump(items)}, status=200)


@view_config(route_name="categories", request_method="POST")
def create_category(request):
    payload, err = _parse_json_body(request)
    if err:
        return err
    try:
        validated = category_schema.load(payload)
    except ValidationError as exc:
        return _json_response({"errors": exc.messages}, status=400)

    service = CatalogService(request.dbsession)
    try:
        created = service.create_category(validated)
    except ConflictError as exc:
        return _json_response({"error": str(exc)}, status=409)
    return _json_response({"data": category_schema.dump(created)}, status=201)


@view_config(route_name="category_detail", request_method="GET")
def get_category(request):
    cat_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    service = CatalogService(request.dbsession)
    try:
        item = service.get_category(cat_id)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"data": category_schema.dump(item)}, status=200)


@view_config(route_name="category_detail", request_method="PUT")
def update_category(request):
    cat_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    payload, err = _parse_json_body(request)
    if err:
        return err
    try:
        validated = category_update_schema.load(payload)
    except ValidationError as exc:
        return _json_response({"errors": exc.messages}, status=400)

    service = CatalogService(request.dbsession)
    try:
        updated = service.update_category(cat_id, validated)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    except ConflictError as exc:
        return _json_response({"error": str(exc)}, status=409)
    return _json_response({"data": category_schema.dump(updated)}, status=200)


@view_config(route_name="category_detail", request_method="DELETE")
def delete_category(request):
    cat_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    service = CatalogService(request.dbsession)
    try:
        service.delete_category(cat_id)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"message": f"Category id={cat_id} deleted."}, status=200)


# --- Product Views ---
@view_config(route_name="products", request_method="GET")
def list_products(request):
    raw_cat_id = request.params.get("category_id")
    cat_id = None
    if raw_cat_id is not None:
        cat_id, err = _parse_int_id(raw_cat_id)
        if err:
            return err
    service = CatalogService(request.dbsession)
    items = service.list_products(category_id=cat_id)
    return _json_response({"data": products_schema.dump(items)}, status=200)


@view_config(route_name="products", request_method="POST")
def create_product(request):
    payload, err = _parse_json_body(request)
    if err:
        return err
    try:
        validated = product_schema.load(payload)
    except ValidationError as exc:
        return _json_response({"errors": exc.messages}, status=400)

    service = CatalogService(request.dbsession)
    try:
        created = service.create_product(validated)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"data": product_schema.dump(created)}, status=201)


@view_config(route_name="product_detail", request_method="GET")
def get_product(request):
    prod_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    service = CatalogService(request.dbsession)
    try:
        item = service.get_product(prod_id)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"data": product_schema.dump(item)}, status=200)


@view_config(route_name="product_detail", request_method="PUT")
def update_product(request):
    prod_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    payload, err = _parse_json_body(request)
    if err:
        return err
    try:
        validated = product_update_schema.load(payload)
    except ValidationError as exc:
        return _json_response({"errors": exc.messages}, status=400)

    service = CatalogService(request.dbsession)
    try:
        updated = service.update_product(prod_id, validated)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"data": product_schema.dump(updated)}, status=200)


@view_config(route_name="product_detail", request_method="DELETE")
def delete_product(request):
    prod_id, err = _parse_int_id(request.matchdict.get("id"))
    if err:
        return err
    service = CatalogService(request.dbsession)
    try:
        service.delete_product(prod_id)
    except NotFoundError as exc:
        return _json_response({"error": str(exc)}, status=404)
    return _json_response({"message": f"Product id={prod_id} deleted."}, status=200)
