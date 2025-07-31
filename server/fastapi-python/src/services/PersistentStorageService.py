from abc import ABC, abstractmethod
from redis import asyncio as aioredis
import src.models as models
from typing import Optional


class PersistentStorageService(ABC):
    @abstractmethod
    async def save_game(self, game: models.Game):
        pass

    @abstractmethod
    async def get_game(self, game_id: str) -> Optional[models.Game]:
        pass

    @abstractmethod
    async def save_team(self, team: models.Team):
        pass

    @abstractmethod
    async def get_team(self, team_id: str) -> Optional[models.Team]:
        pass

    @abstractmethod
    async def get_vote(self, player_id: str) -> Optional:
        pass

    @abstractmethod
    async def save_vote(self, player_id, round_id, vote):
        pass


class RedisPersistentStorageService(PersistentStorageService):
    def __init__(self):
        super().__init__()
        self.redis = aioredis.from_url("redis://localhost:6379", decode_responses=True)

    async def save_game(self, game: models.Game):
        key = f"game:{game.id}"
        await self.redis.set(key, game.model_dump_json())

    async def get_game(self, game_id: str) -> Optional[models.Game]:
        key = f"game:{game_id}"
        game_json = await self.redis.get(key)
        if game_json:
            return models.Game.model_validate_json(game_json)
        return None

    async def save_team(self, team: models.Team):
        key = f"team:{team.id}"
        await self.redis.set(key, team.model_dump_json())

    async def get_team(self, team_id: str) -> Optional[models.Team]:
        team_json = await self.redis.get(f"team:{team_id}")
        if team_json:
            return models.Team.model_validate_json(team_json)
        return None

    async def get_vote(self, player_id, round_id):
        return

    async def save_vote(self, player_id, round_id, vote):
        pass
