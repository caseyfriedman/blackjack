## Languages and Tools
- Backend: Python + [FastAPI](https://fastapi.tiangolo.com/)
- Frontend: React
- Anything else (up to the team to pull in additional tech if needed)

## Running the API Locally
Ensure the following are installed:
- [Python 3.11](https://www.python.org/downloads/release/python-31112/) (or via [pyenv](https://github.com/pyenv/pyenv#installation))
- [Poetry](https://python-poetry.org/docs/master/#installation)

Then run `poetry install` in the project's directory to install all dependencies.

Start redis `docker compose up app_redis` (or install Redis locally and start it)

Then run the application with `poetry run python -m uvicorn src.main:app --reload --host 0.0.0.0`

**Sample Requests**
```shell
$ curl -X POST localhost:8000/predictions/from-word/ -H 'Content-Type: src/json' -d '{"word": "NINJA"}'
{"request":{"word":"NINJA"},"prediction":"TURTLES"}

$ curl -X POST localhost:8000/predictions/from-word/ -H 'Content-Type: src/json' -d '{"word": "Ninja"}'
{"request":{"word":"Ninja"},"prediction":null}

$ curl localhost:8000/predictions
[{"request":{"word":"Ninja"},"prediction":null},{"request":{"word":"NINJA"},"prediction":"TURTLES"}]
```

## Running the API with Docker Compose
TBD


## Pre-Commit
This repo is configured to use pre-commit to manage code hygiene.  Please configure pre-commit before pushing code to
origin.

Instructions: (https://pre-commit.com/)
1. `pip install pre-commit`
2. `pre-commit install`
3. `pre-commit run --all-files` (multiple times until all steps pass)
