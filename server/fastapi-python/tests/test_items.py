from fastapi.testclient import TestClient
from src.main import app
from src.models import GameStatus


def test_basic():
    with TestClient(app) as client:
        response_create_game = client.post("/game/")
        assert response_create_game.status_code == 200
        game_data = response_create_game.json()
        game_id = game_data.get("id")
        assert game_id
        assert len(game_data["deck"]) == 52

        response_deal_game = client.post(f"/game/{game_id}/deal/")
        assert response_deal_game.status_code == 200
        game_data = response_deal_game.json()
        assert game_data["status"] == GameStatus.IN_PROGRESS
