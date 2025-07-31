from redis import asyncio as aioredis
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import src.models as models
from src.services.PersistentStorageService import RedisPersistentStorageService

from src.services.OrchestrateService import OrchestrateService

from src.services.VoteService import VoteService

app = FastAPI(title="Python FastAPI Hackathon")
storage = RedisPersistentStorageService()

voteService = VoteService(storage)
orchestrator = OrchestrateService(voteService)


@app.get("/health/")
async def health_check():
    # health_check_count = await redis.incr("health_checks")
    health_check_count = 1
    return {"Healthy": True, "NumChecks": health_check_count}


@app.get("/game/{gameId}/", response_model=models.Game)
async def getGamestate(gameId: str):
    game = await storage.get_game(gameId)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game


@app.post("/game/", response_model=models.Game)
async def createGame():
    new_game = models.Game()
    new_game.init_game()  # TODO replace w GameService
    await storage.save_game(new_game)
    return new_game

@app.post("/game/{gameId}/deal/", response_model=models.Game)
async def dealGame(gameId:str):
    # Functino to "deal out cards"\
    # Go get the decks, shuffle the cards, assign cards to each hand
    # Update gamestate to include all of the "hands"
    # Change State to "Voting" for player 1
    #  
    orchestrator.deal()
    return {"GameState" : "Voting, Round 1"}



@app.post("/game/{gameId}/team/{teamId}/player/{playerId}/vote/", response_model=models.Game)
async def vote(gameId:str, teamid:str, playerId:str):
    # Functino to "deal out cards"\
    # Go get the decks, shuffle the cards, assign cards to each hand
    # Update gamestate to include all of the "hands"
    # Change State to "Voting" for player 1
    #  

    ##Check and see if everyone has gone, and can we progress to the dealer's turn
    orchestrator.handleVote()
    return {"GameState" : "Voting, Round 1"}

@app.post("/game/{gameId}/team/{teamId}/player/{playerId}/join/", response_model=models.Game)
async def joinTeam(gameId, teamId, playerId):
    # See if team exists, if it does, allow the user to join
    #  if not, create team and add player to team
    return orchestrator.handleTeamRequest(gameId, teamId, playerId)

@app.on_event("startup")
async def populate_cache():
    # await redis.flushall()
    # await redis.set(get_key("predictions", "NINJA"), "TURTLES")
    await storage.save_game(models.DUMMY_GAME)
