PYTHON ?= .venv/bin/python
WORK_DIR ?= build/work

.PHONY: check execute build
check:
	$(PYTHON) scripts/check_book.py

execute: check
	$(PYTHON) scripts/execute_book.py --output "$(WORK_DIR)"

build: execute
	$(PYTHON) scripts/render_book.py --work-dir "$(WORK_DIR)"
