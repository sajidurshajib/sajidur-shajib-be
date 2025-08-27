run:
	uvicorn main:app --reload --port 8000

# For Formatting and linting tasks
ruff-check:
	ruff check .

ruff-check-fix:
	ruff check . --fix

ruff-check-import-fix:
	ruff check . --select I --fix

ruff-format:
	ruff format .

ruff-all:
	ruff check . --fix
	ruff check . --select I --fix
	ruff format .