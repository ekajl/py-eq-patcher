.PHONY: install-dev update-deps check format update test lint

VIRTUAL_ENV ?= .venv
PYTHON ?= python3
PIP = $(VIRTUAL_ENV)/bin/pip
PIP_COMPILE = $(VIRTUAL_ENV)/bin/pip-compile

.venv/bin/python:
	${PYTHON} -m venv ${VIRTUAL_ENV}
	${PIP} install pip-tools

.venv/.install.timestamp: .venv/bin/python pyproject.toml requirements.txt dev-requirements.txt
	${VIRTUAL_ENV}/bin/pip-sync requirements.txt dev-requirements.txt
	touch ${VIRTUAL_ENV}/.install.timestamp

install-dev: .venv/.install.timestamp
	${PIP} install -e .[dev]

update-deps: .venv/.install.timestamp
	${PIP} install --upgrade pip pip-tools
	${PIP_COMPILE} --upgrade --resolver backtracking --output-file requirements.txt pyproject.toml
	${PIP_COMPILE} --upgrade --resolver backtracking --extra dev --output-file dev-requirements.txt pyproject.toml

check: .venv/.install.timestamp
	${PIP} check

update: update-deps check

test: .venv/.install.timestamp
	${VIRTUAL_ENV}/bin/pytest tests/

lint: .venv/.install.timestamp
	${VIRTUAL_ENV}/bin/flake8 src/

format: .venv/.install.timestamp
	${VIRTUAL_ENV}/bin/autopep8 -a -i -r .
