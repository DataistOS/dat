# Define phony targets to prevent conflicts with file names
.PHONY: build clean

# Directories configuration
BUILD_DIR = docs/build
DOCS_SOURCE = docs/source

# Build all: Generate models/docs and compile HTML documentation
build:
	@echo "--- Generating Data Models and Docs ---"
	python3 scripts/generate_dat_docs.py
	python3 scripts/generate_dat_models.py
	@echo "--- Building HTML Documentation ---"
	sphinx-build -M html "$(DOCS_SOURCE)" "$(BUILD_DIR)"

# Clean: Remove all generated build artifacts and models
clean:
	@echo "--- Cleaning build artifacts ---"
	rm -rf docs/build
	rm -rf generated/*
	rm -rf docs/source/models/*.md
