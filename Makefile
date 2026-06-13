.PHONY: build clean

# Build all: Generate models/docs and compile HTML documentation using docs/Makefile
build:
	@echo "--- Generating Data Models and Docs ---"
	python3 scripts/generate_dat_docs.py
	python3 scripts/generate_dat_models.py
	@echo "--- Building Multiversion HTML Documentation ---"
	$(MAKE) -C docs html

# Clean: Remove all generated build artifacts and models
clean:
	@echo "--- Cleaning build artifacts ---"
	rm -rf docs/build
	rm -rf generated/*
	rm -rf docs/source/models/*.md