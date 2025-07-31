from typing import Optional
from src.services.PersistentStorageService import PersistentStorageService

from src.models import Vote 

class VoteService:


    def __init__(self, persistentStorage: PersistentStorageService):
        self.persistentStorage = persistentStorage
        pass

    async def castVote(self, game_id, round_id: str, team_id, player_id: str, vote: Vote):
        await self.persistentStorage.save_vote(game_id, round_id, team_id, player_id, vote)

    def getVotes(self, game_id, round_id, team_id) -> list[Vote]:
        return self.persistentStorage.get_votes(game_id, round_id, team_id)

    def removeVotes(self, game_id, round_id):
        return self.persistentStorage.clear_votes(game_id, round_id)


