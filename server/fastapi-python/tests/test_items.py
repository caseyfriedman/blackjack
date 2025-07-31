from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_post_from_word_uppercase():
    response = client.post("/game/")
    assert response.status_code == 200
    game_data = response.json()
    assert game_data["id"]
    assert game_data["deck"]
