from typing import Optional
from src.services.VoteService import VoteService
from src.models import Game, GameStatus, Hand, Round, Team, Vote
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

    async def calculateTotalVote(self, game_id, round_id, team: Team) -> Optional[Vote]:
        votes = await self.voteService.getVotes(game_id, round_id, team.id)
        votemap = {}
        print(votes)
        if len(votes) < len(team.players):
            return None
        else:
            for vote in votes:
                votemap[vote] = votemap.get(vote, 0) + 1
            if votemap.get(Vote.HIT) == votemap.get(Vote.STAND):
                return Vote.HIT
            else:
                if votemap.get(Vote.HIT) < votemap.get(Vote.STAND):
                    return Vote.STAND
                else:
                    return Vote.HIT

    async def createAndStartANewRound(self, game_id: Game):
        game = await self.getGameState(game_id)
        self.createNewRound(game)
        await self.setGameState(game)
        game = await self.commenceGame(game)
        return game

    async def createNewGame(self) -> Game:
        new_game = Game()
        await self.storageService.save_game(new_game)
        await self.gameService.initializeDeck(new_game.id)
        return await self.storageService.get_game(new_game.id)

    def checkVotes(self, game_id, round_id, team_id):
        return self.voteService.calculateVote()


    def handleVoteAndNext(self, vote: Vote, game_id, round_id, team_id, game: Game):
        if vote == Vote.HIT:
            self.gameService.dealAdditionalCard(game_id, round_id, team_id)
            team_turn_index = self.getCurrentRound(game).team_turn_idx
            hand = self.getCurrentRound(game).team_hands[team_turn_index]
            if self.gameService.getHandValue(hand) > 21:
                self.advanceToNewTeam(game_id)
                
        elif vote == Vote.STAND:
            self.advanceToNewTeam(game_id)

        self.voteService.removeVotes(game_id, round_id)

    async def commenceGame(self, game: Game) -> Game:
        game.status = GameStatus.IN_PROGRESS
        await self.storageService.save_game(game)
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

    async def getGameState(self, game_id: str) -> Optional[Game]:
        return await self.storageService.get_game(game_id)

    async def setGameState(self, game: Game):
        await self.storageService.save_game(game)

    async def restartGame(self, gameId):

        return self.createAndStartANewRound(gameId)




    async def advanceToNewTeam(self, gameId):
        # Update the game state to have  the current turn be \
        # get Game State
        gameState = await self.getGameState(gameId)
        currentRound = gameState.rounds[-1]  # the current round is the last round

        if currentRound.team_turn_idx == len(gameState.teams):
            self.playDealer(gameState)
            gameState.status = GameStatus.COMPLETED
        else:
            currentRound.team_turn_idx += 1

        await self.storageService.save_game(gameState)

    def getCurrentRound(self, game: Game) -> Round:
        return game.rounds[-1]

    def playDealer(self, game: Game):
        currentRound = self.getCurrentRound(game)
        dealerHand = currentRound.dealer_hand
        handValue = self.gameService.getHandValue(dealerHand)
        while handValue < 17:
            self.gameService.dealDealer(game, dealerHand)
        else:
            return



    async def getTeamById(self, gameState:Game, team_id) -> Optional[Team]:
        for team in gameState.teams:
            if team.id == team_id:
                return team
        return None

    async def handleVote(self, vote: Vote, game_id, team_id, player_id):
        
        gameState = await self.getGameState(game_id)
        round = self.getCurrentRound(gameState)
        await self.voteService.castVote(game_id, round.id,team_id,  player_id, vote)
        team = await self.getTeamById(gameState, team_id)
        team.current_votes[player_id] = vote
        newvote = await self.calculateTotalVote(game_id, round.id, team)
        if vote:
            self.handleVoteAndNext(newvote, game_id, round.id, team_id, gameState)
            await self.setGameState(gameState)
        