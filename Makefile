install:
	poetry install --with dev,code-quality,docs

test:
	poetry run pytest --cov=secrets_mcp

integration:
	poetry run pytest -m integration

lint:
	poetry run ruff check --config=.code_quality/ruff.toml secrets_mcp/ tests/
	poetry run ruff format --config=.code_quality/ruff.toml --check secrets_mcp/ tests/
	poetry run mypy --config-file=.code_quality/mypy.ini secrets_mcp/

format:
	poetry run ruff format --config=.code_quality/ruff.toml secrets_mcp/ tests/

docs:
	poetry run mkdocs serve

check: lint test
