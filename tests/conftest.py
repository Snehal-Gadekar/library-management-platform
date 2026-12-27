import pytest

from app import create_app
from database.db import Database


@pytest.fixture(autouse=True)
def reset_database():
    db = Database()
    db.reset()
    yield
    db.reset()


@pytest.fixture
def app():
    application = create_app()
    application.config.update(TESTING=True)
    return application


@pytest.fixture
def client(app):
    return app.test_client()
