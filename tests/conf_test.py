import pytest
import os
from fastapi.testclient import TestClient
from app.main import app
from app.db import get_db
from app.models import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL","postgresql+psycopg2://app:app@localhost:5433/books_test")

test_engine=create_engine(TEST_DATABASE_URL,pool_pre_ping=True)

TestingSessionLocal = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)


@pytest.fixture(scope="session",autouse=True)
def create_schema():
    #clean + create once for the whole session
    #drop all the database table
    Base.metadata.drop_all(bind=test_engine)
    #create a new set
    Base.metadata.create_all(bind=test_engine)
    yield
    #this is the tear down code
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture()

def db_session():
    """
    Each test gets a transaction that rolls back after the test finishes.
    """
    connection=test_engine.connect()
    transaction=connection.begin()
    session=TestingSessionLocal(bind=connection)

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture()

def client(db_session):
    def override_session():
        yield db_session 
    app.dependency_overrides[get_db]=override_session
    with TestClient(app) as c:
        yield c
    
    #this is the teardown code
    app.dependency_overrides.clear()



#autouse fixtures

@pytest.fixture
def first_entry():
    return "a"

@pytest.fixture
def order(first_entry):
    return []


@pytest.fixture
def append_first(order,first_entry):
    return order.append(first_entry)

