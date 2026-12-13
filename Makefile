all: tests

tests:
	@echo "Running tests..."
	@python -m unittest discover -s tests
	@echo "Tests completed."

.PHONY: all tests