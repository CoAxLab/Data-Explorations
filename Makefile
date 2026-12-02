PYTHON ?= python
BUILD_DIR ?= build/review

.PHONY: check execute build
check:
	$(PYTHON) scripts/check_book.py

execute: check
	$(PYTHON) scripts/execute_book.py --output $(BUILD_DIR)

build: execute
	$(PYTHON) scripts/build_book.py build --all --warningiserror --keep-going $(BUILD_DIR)/book
	$(PYTHON) scripts/check_rendered.py $(BUILD_DIR)/book/_build/html
