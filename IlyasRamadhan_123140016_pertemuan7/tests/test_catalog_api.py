import pytest
from webtest import TestApp
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app import main
from app.models import Base, DBSession


@pytest.fixture
def testapp(tmp_path):
    db_file = tmp_path / "test_catalog.sqlite"
    db_url = f"sqlite:///{db_file.as_posix()}"

    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    DBSession.remove()
    DBSession.configure(bind=session)

    wsgi_app = main({}, **{"sqlalchemy.url": db_url})
    app = TestApp(wsgi_app)

    yield app

    DBSession.remove()
    session.close()
    Base.metadata.drop_all(engine)
    engine.dispose()


def test_create_and_list_categories(testapp):
    res_post = testapp.post_json(
        "/api/categories",
        {"name": "Elektronik", "description": "Perangkat elektronik"},
        status=201,
    )
    created_cat = res_post.json["data"]
    assert created_cat["name"] == "Elektronik"
    assert "id" in created_cat

    res_get = testapp.get("/api/categories", status=200)
    assert len(res_get.json["data"]) == 1
    assert res_get.json["data"][0]["name"] == "Elektronik"


def test_create_product_with_relation_and_validation(testapp):
    cat = testapp.post_json(
        "/api/categories",
        {"name": "Aksesoris", "description": "Aksesoris pendukung"},
        status=201,
    ).json["data"]

    res_prod = testapp.post_json(
        "/api/products",
        {
            "category_id": cat["id"],
            "name": "Mouse Wireless",
            "price": 125000,
            "stock": 15,
        },
        status=201,
    )
    prod = res_prod.json["data"]
    assert prod["category_id"] == cat["id"]
    assert prod["category_name"] == "Aksesoris"
    assert prod["name"] == "Mouse Wireless"

    testapp.post_json(
        "/api/products",
        {
            "category_id": cat["id"],
            "name": "Keyboard",
            "price": 250000,
            "stock": -5,
        },
        status=400,
    )

    testapp.post_json(
        "/api/products",
        {
            "category_id": 9999,
            "name": "Monitor",
            "price": 1500000,
            "stock": 3,
        },
        status=404,
    )
