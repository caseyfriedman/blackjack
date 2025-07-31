from pydantic import BaseModel
from enum import Enum
import random

class GameStatus(str, Enum):
    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

class CardSuite(str, Enum):
    HEARTS = "HEARTS"
    DIAMONDS = "DIAMONDS"
    CLUBS = "CLUBS"
    SPADES = "SPADES"

class Vote(str, Enum):
    HIT = "HIT"
    STAND = "STAND"

class CardValue(str, Enum):
    TWO = "2"
    THREE = "3"
    FOUR = "4"
    FIVE = "5"
    SIX = "6"
    SEVEN = "7"
    EIGHT = "8"
    NINE = "9"
    TEN = "10"
    JACK = "J"
    QUEEN = "Q"
    KING = "K"
    ACE = "A"

class Player(BaseModel):
    id: str
    name: str
    team_id: str

class Card(BaseModel):
    suite: CardSuite
    value: CardValue


class Hand(BaseModel):
    id: str
    cards: list[Card] = []

class Team(BaseModel):
    id: str
    player_ids: list[str] = []
    hand_id: str
    current_votes: dict[str, Vote] = {}

class Round(BaseModel):
    id: str
    team_turn: str
    team_hands: dict[str, Hand] = {}

class Game(BaseModel):
    id: str
    team_ids: list[str] = []
    deck: list[Card] = []
    rounds: list[Round] = []
    status: GameStatus = GameStatus.CREATED

    def init_game(self, num_decks=1):
        for _ in range(num_decks):
            self.deck.extend([Card(suite=suite, value=value) for suite in CardSuite for value in CardValue])
        random.shuffle(self.deck)
