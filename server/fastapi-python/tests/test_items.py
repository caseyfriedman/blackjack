from fastapi.testclient import TestClient
from src.main import app
from src.models import GameStatus


def test_basic():
    with TestClient(app) as client:
        # create game
        response_create_game = client.post("/game/")
        assert response_create_game.status_code == 200
        game_data = response_create_game.json()
        game_id = game_data.get("id")
        assert game_id
        assert len(game_data["deck"]) == 52

        # create team1
        team1_id = "team1"
        player_t1_1_id = "player1"
        player_t1_2_id = "player2"
        client.post(f"/game/{game_id}/team/{team1_id}/player/{player_t1_1_id}/join/")
        client.post(f"/game/{game_id}/team/{team1_id}/player/{player_t1_2_id}/join/")
        # create team2
        team2_id = "team2"
        player_t2_1_id = "player3"
        player_t2_2_id = "player4"
        client.post(f"/game/{game_id}/team/{team2_id}/player/{player_t2_1_id}/join/")
        client.post(f"/game/{game_id}/team/{team2_id}/player/{player_t2_2_id}/join/")
        # verify
        response_get_game = client.get(f"/game/{game_id}/")
        game_data = response_get_game.json()
        assert game_data["status"] == GameStatus.CREATED
        from pprint import pprint
        pprint(game_data)
        assert game_data["teams"]
        assert game_data["teams"][0]["id"] == team1_id
        assert game_data["teams"][0]["players"][0]["name"] == player_t1_1_id
        assert game_data["teams"][0]["players"][1]["name"] == player_t1_2_id
        assert game_data["teams"][1]["id"] == team2_id
        assert game_data["teams"][1]["players"][0]["name"] == player_t2_1_id
        assert game_data["teams"][1]["players"][1]["name"] == player_t2_2_id

        # initialize deck
        response_deal_game = client.post(f"/game/{game_id}/deal/")
        assert response_deal_game.status_code == 200
        game_data = response_deal_game.json()
        assert game_data["status"] == GameStatus.IN_PROGRESS

        # vote - everyone stands
        client.post(f"/game/{game_id}/team/{team1_id}/player/{player_t1_1_id}/vote/", json={"vote": "STAND"})
        client.post(f"/game/{game_id}/team/{team1_id}/player/{player_t1_2_id}/vote/", json={"vote": "STAND"})
        client.post(f"/game/{game_id}/team/{team2_id}/player/{player_t2_1_id}/vote/", json={"vote": "STAND"})
        client.post(f"/game/{game_id}/team/{team2_id}/player/{player_t2_2_id}/vote/", json={"vote": "STAND"})
        # now the dealer should have played too
        game_data = client.get(f"/game/{game_id}/").json()
        from pprint import pprint
        pprint(game_data)
        assert False