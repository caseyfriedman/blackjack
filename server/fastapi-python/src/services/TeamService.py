from abc import ABC
from PersistentStorageService import PersistentStorageService

class TeamService:


    def __init__(self, storageService: PersistentStorageService):
        self.teams = {}


    def handleTeamRequest(self, gameid, teamid, userid):
        if not self.teamExists(gameid, teamid):
            self.createTeam(gameid, teamid)
        self.addToTeam(teamid, userid)

    
    def createTeam(self, gameid, teamid) -> str:
        pass

    def addToTeam(self, gameid, teamid, userid):
        pass

    def teamExists(self, gameid, teamid) -> bool:
        pass


