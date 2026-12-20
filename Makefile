run:
	python3 currency_fx.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile currency_fx.py

.PHONY: run test lint
