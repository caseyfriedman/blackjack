from abc import ABC, abstractmethod
from redis import asyncio as aioredis
import src.models as models
from typing import Optional


class PersistentStorageService(ABC):

    @abstractmethod
    def save_game(self, game: models.Game):
        pass

    @abstractmethod
    def get_game(self, game_id: str) -> str:
        pass

class RedisPersistentStorageService(PersistentStorageService):
    def __init__(self):
        super().__init__()
        self.redis = aioredis.from_url("redis://localhost:6379", decode_responses=True)

    async def save_game(self, game: models.Game):
        key = game.id
        await self.redis.set(key, game.model_dump_json())

    async def get_game(self, game_id: str) -> Optional[models.Game]:
        game_json = await self.redis.get(game_id)
        if game_json:
            return models.Game.model_validate_json(game_json)
        return None