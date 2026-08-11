from fastapi.testclient import TestClient
from main import app


# ⭐ TestClient lets us send requests to our FastAPI app
# directly from the test code.
client = TestClient(app)


# ==========================================================
# TEST HOME API
# ==========================================================

def test_home():

    # ⭐ Send GET request to "/"
    response = client.get("/")

    # Check whether API returned successful status code.
    assert response.status_code == 200

    # ⭐ Check whether response data is what we expected.
    assert response.json() == {
        "message": "Hello Mohit"
    }


# ==========================================================
# TEST ADD API
# ==========================================================

def test_add():

    # Send GET request with query parameters.
    # /add?a=5&b=3
    response = client.get("/add?a=5&b=3")

    # Check status code.
    assert response.status_code == 200

    # Check returned result.
    assert response.json() == {
        "result": 8
    }