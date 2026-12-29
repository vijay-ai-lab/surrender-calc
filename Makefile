.PHONY: verify lint test

verify: lint test

lint:
	ruff check .
	ruff format --check .

test:
	python -m pytest --cov=app_core --cov-fail-under=80 -p no:cacheprovider

# drill 1798570766
