.PHONY: test sync-version clean

test:
	python3 tests/test_compose_smoke.py

sync-version:
	python3 scripts/sync_version.py

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
