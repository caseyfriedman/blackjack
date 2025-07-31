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
    def get_votes(self, game_id, round_id, team_id) -> Optional[list[models.Vote]]:
        pass

    @abstractmethod
    async def save_vote(self, game_id, round_id, team_id, player_id, vote):
        pass
    
    @abstractmethod
    def clear_votes(self, game_id, round_id):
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
    
    async def get_vote(self, game_id, round_id, team_id):
        vote_json = await self.redis.get(f"vote:{game_id}:{round_id}:{team_id}:{player_id}")
        if vote_json:
            return models.Team.model_validate_json(vote_json)
        return None

    async def save_vote(self, game_id, round_id, team_id, player_id, vote: models.Vote):
        key = f"vote:{game_id}:{round_id}:{team_id}:{player_id}"
        await self.redis.set(key, vote.model_dump_json())

    async def clear_votes(self, game_id, round_id):
        key = f"vote:{game_id}:{round_id}:*"
        for key in self.redis.scan_iter(key):
            self.redis.delete(key)

    async def get_votes(self, game_id, round_id, team_id) -> list[models.Vote]:
        key = f"vote:{game_id}:{round_id}:{team_id}*"
        return [x async for x in self.redis.scan_iter(key)] or []
