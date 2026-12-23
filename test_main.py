import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from database import get_session
from main import app

engine = create_engine(
    "postgresql+psycopg://postgres:Akash8904@localhost:5432/training_test"
)

@pytest.fixture
def client():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)

    def test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = test_session
    yield TestClient(app)
    app.dependency_overrides.clear()

def test_create_and_read(client):
    created = client.post("/items/", json={"name": "Pen", "description": "Blue pen"})
    assert created.status_code == 201
    item_id = created.json()["id"]
    assert client.get(f"/items/{item_id}").json()["name"] == "Pen"

def test_missing_item(client):
    assert client.get("/items/999").status_code == 404

