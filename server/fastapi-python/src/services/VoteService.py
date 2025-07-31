from typing import Optional
from src.services.PersistentStorageService import PersistentStorageService

from src.models import Vote 

class VoteService:


    def __init__(self, persistentStorage: PersistentStorageService):
        self.persistentStorage = persistentStorage
        pass


    def castVote(self, vote: Vote, gameId: str, playerId: str):
        self.persistentStorage.save(vote)
        
    def calculateVote(self, round_id, team_id) -> Optional[Vote]:
        if self.persistentStorage:
            pass
        #if everyone has voted, return Vote, otherwise return None
        return

    def handleVote(self):
        pass
