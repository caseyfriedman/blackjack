from src.services.VoteService import VoteService
from src.models import Game, GameStatus, Hand, Round, Vote
from src.services.GameService import GameService
from src.services.PersistentStorageService import PersistentStorageService
from src.services.TeamService import TeamService


class OrchestrateService:
    def __init__(
        self,
        voteService: VoteService,
        gameService: GameService,
        storageService: PersistentStorageService,
        teamService: TeamService,
    ):
        self.voteService = voteService
        self.gameService = gameService
        self.storageService = storageService
        self.teamService = teamService

    async def createAndStartANewRound(self, game_id: str) -> Game:
        game = await self.getGameState(game_id)
        self.createNewRound(game)
        game = await self.commenceGame(game)
        return game

    async def createNewGame(self) -> Game:
        new_game = Game()
        await self.storageService.save_game(new_game)
        await self.gameService.initializeDeck(new_game.id)  # TODO replace w GameService
        await self.storageService.save_game(new_game)
        return new_game

    def checkVotes(self, game_id, round_id, team_id):
        return self.voteService.calculateVote()

    def handleVoteAndNext(self, vote: Vote, game_id, round_id, team_id):
        if vote == Vote.HIT:
            self.gameService.dealAdditionalCard(game_id, round_id, team_id)
        elif vote == Vote.STAND:
            self.advanceToNewTeam(game_id)

    async def commenceGame(self, game: Game) -> Game:
        game.status = GameStatus.IN_PROGRESS
        return await self.gameService.onNewRound(
            game.id, game.rounds[-1].id
        )  # This function saves teh game state. We might want to be more mindful of where we are saving the game state

    def createNewRound(self, game: Game) -> str:
        round_id = f"round{len(game.rounds) + 1}"

        newRound = Round(
            id=round_id,
            team_turn_idx=0,
            team_hands={},
            dealer_hand=Hand(id="dealer_hand", cards=[]),
        )

        game.rounds.append(newRound)
        return round_id

    def handleNewRound(self, game_id):
        new_round_id = OrchestrateService.createNewRound(game_id)  ####FIX
        self.gameService.onNewRound(game_id, round_id=new_round_id)

    async def getGameState(self, game_id: str) -> Game:
        return await self.storageService.get_game(game_id)

    async def advanceToNewTeam(self, gameId):
        # Update the game state to have  the current turn be \
        # get Game State
        gameState = await self.getGameState(gameId)
        currentRound = gameState.rounds[-1]  # the current round is the last round

        if currentRound.team_turn_idx == len(
            gameState.teams
        ):  # TODO figure out a better way to this is the index
            self.playDealer(gameState)
        else:
            currentRound.team_turn_idx += 1

        await self.storageService.save_game(gameState)

    def playDealer(self, game: Game): ...

    def handleTeamRequest(self, game_id, team_id, player_id):
        self.teamService.handleTeamRequest(game_id, team_id, player_id)

    def handleVote(self, game_id, Vote: Vote):
        self.voteService.castVote(Vote)
        if self.voteService.allVotesCast():
            # self.advanceToNextTeam(
            #     gameid,
            # )
            # go to next round
            pass
