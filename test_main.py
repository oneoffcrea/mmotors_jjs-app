from fastapi.testclient import TestClient
from main import app

client = TestClient(app)  

def test_hello():
    reponse = client.get("/")  
    assert reponse.status_code == 200  
    assert reponse.json() == {"message": "Hello World"}