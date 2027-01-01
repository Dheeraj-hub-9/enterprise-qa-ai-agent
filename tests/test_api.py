from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health():
    response=client.get("/health")
    assert response.status_code==200 and response.json()["status"]=="ok"
def test_register_and_login():
    import uuid
    email=f"{uuid.uuid4().hex}@example.com"
    register=client.post("/auth/register",json={"email":email,"password":"StrongPass123!"})
    assert register.status_code==201
    login=client.post("/auth/login",json={"email":email,"password":"StrongPass123!"})
    assert login.status_code==200 and login.json()["access_token"]
