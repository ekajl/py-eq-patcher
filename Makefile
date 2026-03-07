.PHONY: install-dev update-deps check

install-dev:
	pip install -e .[dev]

update-deps:
	pip install --upgrade pip pip-tools
	pip-compile --upgrade --resolver backtracking --output-file requirements.txt pyproject.toml
	pip-compile --upgrade --resolver backtracking --extra dev --output-file dev-requirements.txt pyproject.toml

check: 
	pip check

update: install-dev update-deps check
