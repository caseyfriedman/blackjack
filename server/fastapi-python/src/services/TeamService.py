from abc import ABC
from src.services.PersistentStorageService import PersistentStorageService
import src.models as models

class TeamService:


    def __init__(self, storageService: PersistentStorageService):
        self.storage = storageService


    async def handleTeamRequest(self, gameid, teamid, userid):
        if not await self.teamExists(gameid, teamid):
            await self.createTeam(gameid, teamid)
        await self.addToTeam(gameid, teamid, userid)

    
    async def createTeam(self, gameid, teamid) -> str:
        new_team = models.Team(id=teamid, game_id=gameid)
        game = await self.storage.get_game(gameid)
        if game.status != models.GameStatus.CREATED:
            raise Exception("Cannot create team in a game that is not in CREATED state")
        game.teams.append(new_team)
        await self.storage.save_game(game)
        await self.storage.save_team(new_team)
        return new_team.id

    async def addToTeam(self, gameid, teamid, player_name):
        team = await self.storage.get_team(teamid)
        if not team:
            raise Exception(f"Team {teamid} does not exist")
        if team.game_id != gameid:
            raise Exception(f"Team {teamid} does not belong to game {gameid}")
        game = await self.storage.get_game(gameid)
        if not game:
            raise Exception(f"Game {gameid} does not exist")
        if game.status != models.GameStatus.CREATED:
            raise Exception(f"Cannot add player to team {teamid} in game {gameid} that is not in CREATED state")
        if player_name in [player.name for player in team.players]:
            raise Exception(f"Player {player_name} already exists in team {teamid}")

        team.players.append(models.Player(name=player_name))
        await self.storage.save_team(team)

    async def teamExists(self, gameid, teamid) -> bool:
        print("Checkign if team exists")
        team = await self.storage.get_team(teamid)
        print(team)
        if team and team.game_id == gameid:
            return True
        print("Team does not exiwsts")
        return False


