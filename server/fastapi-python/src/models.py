from pydantic import BaseModel
from enum import Enum
import random
import uuid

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
    players: list[Player] = []
    current_votes: dict[str, Vote] = {}

class Round(BaseModel):
    id: str
    team_turn: str
    team_hands: dict[str, Hand] = {}
    dealer_hand: Hand = None


class Game(BaseModel):
    id: str = str(uuid.uuid4())
    teams: list[Team] = []
    deck: list[Card] = []
    rounds: list[Round] = []
    status: GameStatus = GameStatus.CREATED

    def init_game(self, num_decks=1):
        for _ in range(num_decks):
            self.deck.extend([Card(suite=suite, value=value) for suite in CardSuite for value in CardValue])
        random.shuffle(self.deck)


# For FE integration only
DUMMY_GAME = Game(
    id="dummy-game",
    teams=[
        Team(
            id="team1",
            players=[
                Player(id="player1", name="Alice", team_id="team1"),
                Player(id="player2", name="Bob", team_id="team1")
            ],
            current_votes={"player1": Vote.HIT},
        ),
        Team(
            id="team2",
            players=[
                Player(id="player3", name="Charlie", team_id="team2"),
                Player(id="player4", name="David", team_id="team2")
            ],
            current_votes={},
        )
    ],
    deck=[Card(suite=CardSuite.HEARTS, value=CardValue.ACE)],
    rounds=[
        Round(
            id="round1",
            team_turn="team1",
            team_hands={
                "team1": Hand(id="hand1", cards=[Card(suite=CardSuite.HEARTS, value=CardValue.TWO)]),
                "team2": Hand(id="hand2", cards=[Card(suite=CardSuite.DIAMONDS, value=CardValue.THREE)])
            },
            dealer_hand=Hand(id="dealer_hand", cards=[Card(suite=CardSuite.SPADES, value=CardValue.FOUR)]),
        )
    ],
    status=GameStatus.IN_PROGRESS
)