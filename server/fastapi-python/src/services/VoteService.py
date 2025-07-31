from src.services.PersistentStorageService import PersistentStorageService

from src.models import Vote


class VoteService:


    def __init__(self, persistentStorage: PersistentStorageService):
        self.persistentStorage = persistentStorage
        pass


    def castVote(self, vote: Vote, gameId: str, playerId: str):
        self.persistentStorage.save(vote)
        

    def handleVote(self):
        pass
