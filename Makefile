.PHONY: run test-auth

run:
	uv run python app.py

test-auth:
	uv run python test_auth.py
