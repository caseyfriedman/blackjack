from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import src.models as models
from src.services.PersistentStorageService import RedisPersistentStorageService

from src.services.OrchestrateService import OrchestrateService

from src.services.VoteService import VoteService
from src.services.TeamService import TeamService
from src.services.GameService import GameService


@asynccontextmanager
async def lifespan(a: FastAPI):
    storage = RedisPersistentStorageService()
    a.state.storage = storage
    a.state.gameService = GameService(a.state.storage)
    a.state.voteService = VoteService(a.state.storage)
    a.state.teamService = TeamService(a.state.storage)
    a.state.orchestrator = OrchestrateService(
        voteService=a.state.voteService,
        gameService=a.state.gameService,
        storageService=a.state.storage,
        teamService=a.state.teamService,
    )

    await a.state.storage.save_game(models.DUMMY_GAME)
    yield

    await a.state.storage.redis.aclose()
    await a.state.storage.redis.connection_pool.disconnect()


app = FastAPI(title="Python FastAPI Hackathon", lifespan=lifespan)


@app.get("/health/")
async def health_check():
    # health_check_count = await redis.incr("health_checks")
    health_check_count = 1
    return {"Healthy": True, "NumChecks": health_check_count}


@app.get("/game/{gameId}/", response_model=models.Game)
async def getGamestate(gameId: str):
    game = await app.state.storage.get_game(gameId)
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
    return game


@app.post("/game/", response_model=models.Game)
async def createGame():
    return await app.state.orchestrator.createNewGame()


@app.post("/game/{gameId}/deal/", response_model=models.Game)
async def dealGame(gameId: str):
    # Functino to "deal out cards"\
    # Go get the decks, shuffle the cards, assign cards to each hand
    # Update gamestate to include all of the "hands"
    # Change State to "Voting" for player 1
    #
    return await app.state.orchestrator.createAndStartANewRound(gameId)


class VoteBody(BaseModel):
    vote: models.Vote

@app.post(
    "/game/{gameId}/restart/", response_model=models.Game
)
async def restart(gameId: str):
    return await app.state.orchestrator.restartGame(gameId)

@app.post(
    "/game/{gameId}/team/{teamId}/player/{playerId}/vote/", response_model=None
)
async def vote(gameId: str, teamid: str, playerId: str, requestBody: VoteBody):
    print("Votijng!")
    return await app.state.orchestrator.handleVote(requestBody.vote, gameId, teamid, playerId)


@app.post("/game/{gameId}/team/{teamId}/player/{playerId}/join/")
async def joinTeam(gameId, teamId, playerId):
    # See if team exists, if it does, allow the user to join
    #  if not, create team and add player to team
    print("Joined TEam")
    await app.state.teamService.handleTeamRequest(gameId, teamId, playerId)
