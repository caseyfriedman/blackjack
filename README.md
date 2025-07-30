# Hackathon: Blackjack, But Harder

## Summary:
The Hackathon project is an opportunity for you to meet and collaborate with folks at the company, as well as a chance for you to show off your skills and potentially even teach something or learn something new on a fun project.

**Today's project**: As a group, build a game of collaborative Blackjack. Each "seat" at the table plays against the Dealer.  Each seat is represent the collective votes of a team. For each hand of blackjack: Each player on a team votes on whether to "hit" or "stand" to determine the next action. If the players on a team don't agree, the game will decide how to proceed. Teams start with some money, and lose when they run out. Defining "agreement" and the exact role of the game in taking action when teams disagree is up to the group.

Listed below are a set of REST APIs to flesh out that should support the workflow, to get the group started.

## Basic Rules of Blackjack
[Video Tutorial](https://www.youtube.com/watch?v=xjqTIzYkGdI)

 - Number cards are worth their face value
 - Face cards are worth 10
 - Aces can be 1 or 11
 - Teams are dealt two cards each and can then "hit" or "stand"
   - Hitting draws another card, going over 21 immediately loses that hand
   - Standing keeps the current hand
 - A winning hand is higher value than the dealer without going over 21


## Example round of Team Blackjack
Dealer is showing an 8, with their other card (K) hidden (18 total)

Team 1 (Bob and Alice) starts with 5 and 10 (15)

Team 2 (Cedric and Dan) starts with 10 and 7 (17)

- Bob votes to hit; Alice votes to hit
- -> A 4 is drawn bringing them to 19 (5,10,4)
- Bob votes to stand; Alice votes to hit
- -> Game breaks elects to stand leaving them at 17 (10,7)
- Play passes to Team 2
- Cedric votes to stand; Dan votes to hit
- -> Game elects to hit
- -> A ten is drawn bringing them to 27 (10
- Team 2 busts
- Dealer Stays at 18
- Team 1 Wins with 19

## MVP Deliverables for the group:
- A backend server that accepts player input and returns game state to run a hand of blackjack
  - State should be maintained in some kind of data store
  - The Backend team should exercise their endpoints via REST (feel free to use tools like curl/Postman/Jupyter/etc)
- A frontend that will poll and render the simple state of the table to demo the game.

## Minimum REST APIs to build - flesh these out in planning
- `POST /game` - Create a new Game, returns a Game object including a GameID, this should return the global gamestate 
- `POST /game/{gameid}/team/{teamId}/join` - Allow a user to Join a Team Via Gameid, passing in their name
- `GET /game/{gameid}/` - Fetch the game state (the frontend will poll this endpoint)
- `POST /game/{gameid}/deal` - Deal the next hand to the table, if the current game is complete
- `POST /game/{gameid}/team/{teamid}/player/{playerId}/vote` - Submit a vote if it is your turn (Hit or Stay)

## Some Decisions to make (not comprehensive)
- How do you express the various types of data? (Cards, Decks, Teams, Players)
- How many seats or teams?
- How many card decks?
- How do you break ties in voting?
- Can you overwrite your vote once submitted?
- How should betting work? can start with a simple hardcoded bet

## Stretch goals for if you have time and resources
TBD by candidate+team - some ideas:
- A computer player to join a team and vote
- Modeling more advanced Blackjack gameplay like splitting, doubling down, insurance bets
- An incentive for teammates to misalign incentives (eg. house offers bonus to one player if the team loses loses the other's knowledge)
- An information display for card counters

## Team Roles:
Team Lead/Engineer: You - Point person for architecture, scope and task ownership. You will contribute code primarily to the backend. You'll lead a short Demo and and Q&A (~15-20min) at the end of the day.

Tips/Guidance for the Team Lead
- Prefer ensuring connectivity works by integrating server and client early, even with incomplete/mock data
- Breaking the project up and keeping the group moving toward stated milestones is equally as important as coding things yourself. Communication is key.
- Flexibility is expected! What you plan in the morning is most often not exactly what gets built as the team iterates.
- AI/LLM usage is not prohibited, but prefer coding without using those tools, and communicating with the group if/when you do use them.

Engineers: Backend: subset of 1-2 at a time among Flourish engineers, et al; Frontend - one Flourish frontend engineer, switching around midday

## Rough Itinerary:
- 9am - Morning planning meeting - goal: flesh out api contracts, data models, and tasks
- 09:30 - 10:00 - Start development
- Lunch Break  12-12:30
- After lunch (~1:00pm) - Continue working toward MVP and any strech goals
- ~5:00: Demo and Q&A session - (or earlier if possible)

## Languages/Tools:
Python (FastAPI), Javascript, anything else ( ultimately up to the candidate+team )

## Backend Start Commands ##
### Manage Python environment ###
#### Poetry install ####
`poetry install`
#### Poety add dependency ####
`poetry add {dependency}`
#### Notebooks (with Django) ####
`poetry run python manage.py shell_plus --notebook`

## Frontend Start Commands ##
### Create React App - Fontend ###
`npm install`
`npm start`
