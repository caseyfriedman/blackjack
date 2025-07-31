from redis import asyncio as aioredis
from fastapi import FastAPI
from pydantic import BaseModel


class MyModel(BaseModel):
    field: str


app = FastAPI(title="Python FastAPI Hackathon")
redis = aioredis.from_url("redis://localhost:6379", decode_responses=True)

@app.get("/health/")
async def health_check():
    health_check_count = await redis.incr("health_checks")
    return {"Healthy": True, "NumChecks": health_check_count}


@app.get("/game/{gameId}")
async def getGamestate(gameid:str):
    return {"State" : "Dealing"}

@app.post("/game/", response_model=MyModel)
async def createGame(bar: MyModel):
    # Example

    #new Game Object
    # new GameState Object
    # return GameState with
    return "123"

@app.post("/game/{gameId}/deal", response_model=MyModel)
async def dealGame(gameId:str):
    # Functino to "deal out cards"\
    # Go get the decks, shuffle the cards, assign cards to each hand
    # Update gamestate to include all of the "hands"
    # Change State to "Voting" for player 1
    #  
    return {"GameState" : "Voting, Round 1"}



@app.post("/game/{gameid}/team/{teamId}/player/{playerId}/vote", response_model=MyModel)
async def vote(gameid:str, teamid:str, playerId:str):
    # Functino to "deal out cards"\
    # Go get the decks, shuffle the cards, assign cards to each hand
    # Update gamestate to include all of the "hands"
    # Change State to "Voting" for player 1
    #  
    return {"GameState" : "Voting, Round 1"}

@app.post("/game/{gameId}/team/{teamId}/join", response_model=MyModel)
async def joinTeam(gameId, teamId):
    # See if team exists, if it does, allow the user to join
    #  if not, create team and add player to team
    return {"GameState" : "Voting, Round 1"}

@app.on_event("startup")
async def populate_cache():
    await redis.flushall()
    # await redis.set(get_key("predictions", "NINJA"), "TURTLES")
