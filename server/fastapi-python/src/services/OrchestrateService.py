from src.services.VoteService import VoteService
from src.models import Game, Vote

class OrchestrateService:

    def __init__(self, voteService : VoteService):
        self.voteService = voteService


    def getGameState(self, gameId: str) -> Game:
        ...

    def advancePlayers(self, gameId):
        #Update the game state to have  the current turn be \
        
        # get Game State
        gameState = self.getGameState(gameId)
        currentRound = gameState.rounds[-1] #the current round is the last round
        

        if currentRound.team_turn == self.getLastTeam() : #TODO figure out a better way to 
            self.playDealer(gameState)
            


## Do we want functions to be pure? Not modify the game state as we pass it in
    def playDealer(self, game: Game):
        currentRound.team_turn == "dealer"
        self.handlePlayer("dealer", game)


        
    def handlePlayer():
        pass

    def getLastTeam(self, game:Game) -> str:
        pass

    def handleVote(self, Vote:Vote):

        self.voteService.castVote(Vote)


        if self.voteService.allVotesCast():
            self.advanceToNextTeam(gameid, )
            #go to next round
