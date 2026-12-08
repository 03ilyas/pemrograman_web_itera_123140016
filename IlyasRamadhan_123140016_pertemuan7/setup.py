from setuptools import find_packages, setup

requires = [
    "pyramid",
    "waitress",
    "sqlalchemy",
    "psycopg2-binary",
    "marshmallow",
    "alembic",
    "python-dotenv",
    "pytest",
    "webtest",
]

setup(
    name="p7_catalog_api",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=requires,
    entry_points={
        "paste.app_factory": [
            "main = app:main",
        ],
    },
)
