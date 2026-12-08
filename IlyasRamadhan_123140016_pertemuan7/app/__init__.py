import os
from dotenv import load_dotenv
from pyramid.config import Configurator


def main(global_config, **settings):
    load_dotenv()
    if not settings.get("sqlalchemy.url") and os.getenv("DATABASE_URL"):
        settings["sqlalchemy.url"] = os.getenv("DATABASE_URL")

    config = Configurator(settings=settings)
    config.include("app.models")
    config.include("app.routes")
    config.scan("app.views")
    return config.make_wsgi_app()
