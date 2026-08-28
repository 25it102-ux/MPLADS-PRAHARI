from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)

def test_health(): assert client.get("/health").status_code==200
def test_docs(): assert client.get("/docs").status_code==200
def test_dashboard(): assert client.get("/api/dashboard/stats").status_code==200
