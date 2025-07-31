from src.services.PersistentStorageService import PersistentStorageService
import src.models as models
import random
import uuid


class GameService:
    def __init__(self, storage_service: PersistentStorageService):
        self.storage = storage_service


    def cardValueToNumber(v: models.CardValue):
        if v == models.CardValue.KING or v == models.CardValue.QUEEN or v == models.CardValue.JACK:
            return 10
        else:
            return int(v) 

    def getHandValue(hand: models.Hand):
        total = 0
        aces = []
        for card in hand.cards:
            if card.value == models.CardValue.ACE:
                aces.append(1)
            else:
                total += GameService.cardValueToNumber(card.value)


        for ace in aces:
            if 11 + total > 21:
                total += 1
            else:
                total += 11


        

    async def initializeDeck(
        self, game_id: str, number_of_decks: int = 1
    ) -> models.Game:
        game = await self.storage.get_game(game_id)
        if not game:
            raise Exception(f"Game with ID {game_id} does not exist.")
        if game.deck:
            raise Exception(f"Deck for game {game_id} is already initialized.")
        for _ in range(number_of_decks):
            game.deck.extend(
                [
                    models.Card(suite=suite, value=value)
                    for suite in models.CardSuite
                    for value in models.CardValue
                ]
            )
        random.shuffle(game.deck)
        await self.storage.save_game(game)
        return game

    async def onNewRound(self, gameId: str, roundId: str) -> models.Game:
        game = await self.storage.get_game(gameId)
        if not game:
            raise Exception(f"Game with ID {gameId} does not exist.")
        round = next((r for r in game.rounds if r.id == roundId), None)
        if not round:
            raise Exception(f"Round with ID {roundId} does not exist in game {gameId}.")
        # hand out 2 cards to each team
        for team in game.teams:
            hand = models.Hand(id=str(uuid.uuid4()))
            hand.cards = [game.deck.pop() for _ in range(2)]
            round.team_hands[team.id] = hand
        # hand out 2 cards to dealer
        dealer_hand = models.Hand(id=str(uuid.uuid4()))
        dealer_hand.cards = [game.deck.pop() for _ in range(2)]
        round.dealer_hand = dealer_hand

        await self.storage.save_game(game)
        return game


    def dealDealer(self, game: models.Game, hand):
        if not game:
            raise Exception(f"Game with ID {gameId} does not exist.")
        round = next((r for r in game.rounds if r.id == roundId), None)
        if not round:
            raise Exception(f"Round with ID {roundId} does not exist in game {gameId}.")
        if not hand:
            hand = round.team_hands.get(teamId)
            if not hand:
                raise Exception(
                    f"Team with ID {teamId} does not have a hand in round {roundId}."
                )
            
        hand.cards.append(game.deck.pop())
        self.storage.save_game(game)
        return game

    def dealAdditionalCard(self, gameId: str, roundId: str, teamId: str, hand=None) -> models.Game:
        game = self.storage.get_game(gameId)
        if not game:
            raise Exception(f"Game with ID {gameId} does not exist.")
        round = next((r for r in game.rounds if r.id == roundId), None)
        if not round:
            raise Exception(f"Round with ID {roundId} does not exist in game {gameId}.")
        hand = round.team_hands.get(teamId)
        if not hand:
            raise Exception(
                f"Team with ID {teamId} does not have a hand in round {roundId}."
            )
        hand.cards.append(game.deck.pop())
        self.storage.save_game(game)
        return game
