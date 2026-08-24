.PHONY: test lint

lint:
	python3 scripts/check_runbook_sections.py runbooks

test: lint
	python3 scripts/check_runbook_sections.py --self-test
