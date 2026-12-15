PYTHON ?= .venv/bin/python
WORK_DIR ?= build/work

.PHONY: check execute build publish
check:
	$(PYTHON) scripts/check_book.py

execute: check
	$(PYTHON) scripts/execute_book.py --output "$(WORK_DIR)"

build: execute
	$(PYTHON) scripts/render_book.py --work-dir "$(WORK_DIR)"

# Explicitly deploy the verified output to the existing GitHub Pages branch.
publish: build
	git fetch origin gh-pages
	$(PYTHON) -m ghp_import -n -p book/_build/html
