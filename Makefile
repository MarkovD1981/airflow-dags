.PHONY: help install lint test dagbag clean

-include .env
export

help:
	@echo "make install   — создать venv и установить зависимости"
	@echo "make lint      — ruff check"
	@echo "make test      — pytest"
	@echo "make dagbag    — проверить DAG'и (dagbag)"
	@echo "make clean     — удалить кэши"

install:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -r requirements-dev.txt

lint:
	.venv/bin/ruff check .

test:
	.venv/bin/pytest tests/ -v

dagbag:
	.venv/bin/python -c "import sys; sys.path.insert(0, 'dags'); from airflow.models import DagBag; sys.path.insert(0, 'dags'); db = DagBag('dags', include_examples=False); assert len(db.dags) > 0, 'No DAGs found'; print('DAGs:', list(db.dags.keys()))"

clean:
	rm -rf .pytest_cache .ruff_cache __pycache__ dags/__pycache__ tests/__pycache__
