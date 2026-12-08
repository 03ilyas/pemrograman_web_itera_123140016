from sqlalchemy import engine_from_config

from .category import Category  # noqa: F401
from .meta import Base, DBSession  # noqa: F401
from .product import Product  # noqa: F401


def init_engine(settings):
    engine = engine_from_config(settings, "sqlalchemy.")
    DBSession.configure(bind=engine)
    Base.metadata.bind = engine
    return engine


def includeme(config):
    settings = config.get_settings()
    init_engine(settings)
    config.add_request_method(lambda request: DBSession, "dbsession", reify=True)
